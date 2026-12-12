"""Inspect the hypotheses and text of the one-spare lemma for the unmatched diamond."""
import sys
if not (__debug__ and sys.flags.isolated and sys.dont_write_bytecode and sys.flags.no_site):
    raise SystemExit('Use unoptimised python3 -IBS.')
import copy, hashlib, json, os, stat
from pathlib import Path

DOCS = ('central-pair.txt', 'flexible-bank.md', 'singleton-append.txt')
ROWS = ('W', 'J', 'K', 'B')
SCOPE = 'e88243bb2f7df78c05c91e406803a7a33ae65b17566697f26745649c0e1828e4'
GUIDE = 'cbebe21df57f3e0b822c65b77ce99533ff0764cea74882c596d97d79d876cb66'

def require(test,reason):
    if not test: raise ValueError(reason)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def canonical(x):
    return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()

def unique(pairs):
    d = dict(pairs)
    require(len(d)==len(pairs),'duplicate key')
    return d

def check_document_map(raw, contents):
    require(sha(raw)==SCOPE,'unknown source or branch')
    z = json.loads(raw,object_pairs_hook=unique)
    require(raw==canonical(z),'noncanonical scope')
    require(set(z['documents'])==set(contents)==set(DOCS),'missing or unrelated source')
    for n, b in contents.items():
        require(z['documents'][n]=={'bytes':len(b),'sha256':sha(b)},'wrong source text')
    paragraphs=contents['flexible-bank.md'].splitlines(keepends=True)
    for a in z['steps']:
        line=paragraphs[a['line']-1]
        require(sha(line)==a['sha256'] and line.startswith(str(a['step']).encode()+b'. **'),'wrong step')
    return z

def safe(p):
    flags=os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK
    with os.fdopen(os.open(p,flags),'rb') as f:
        st=os.fstat(f.fileno())
        require(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and not st.st_mode&0o7111 and st.st_size<=24000,'not an independent ordinary source file')
        b=f.read(24001)
        require(len(b)==st.st_size,'read changed')
        return b

def inspect():
    here=Path(__file__).absolute()
    require(here.resolve()==here,'linked checkout')
    root=here.parent
    require({p.name for p in root.iterdir()}==set(DOCS)|{'README.md','sources.json','review.py'},'wrong file set')
    safe(here)
    require(sha(safe(root/'README.md'))==GUIDE,'wrong proof text')
    docs={n:safe(root/n) for n in DOCS}
    raw=safe(root/'sources.json')
    return check_document_map(raw,docs),raw,docs

def check_form(s):
    # A shape test on hypotheses as stated, never a test of a numerical valuation.
    fields={'branch','rows','rooms','physical','recipient','spare','old_literal_EFX',
            'self_floors','common_weak_h','all_physical_deletions','nonnegative_additive','W_new_funds'}
    require(type(s) is dict and set(s)==fields,'wrong hypothesis record')
    require(s['rows']==list(ROWS),'wrong owner labels')
    require(type(s['self_floors']) is dict and set(s['self_floors'])==set(ROWS)
            and all(x is True for x in s['self_floors'].values()),'each owner must fund its own marker')
    require(all(s[k] is True for k in ('old_literal_EFX','common_weak_h','all_physical_deletions','nonnegative_additive')),'missing valuation or EFX hypothesis')
    require(type(s['physical']) is list and len(s['physical'])==10 and all(type(g) is str and g for g in s['physical']),'wrong physical goods')
    goods=set(s['physical'])
    require(len(goods)==10 and 'h' in goods,'ten distinct goods including h required')
    rooms=s['rooms']
    require(type(rooms) is dict and set(rooms)==set(ROWS) and
            all(type(q) is list and all(type(g) is str and g in goods for g in q) for q in rooms.values()),'wrong rooms')
    assigned=[g for q in rooms.values() for g in q]
    require(sorted(map(len,rooms.values()))==[1,2,3,3] and len(set(assigned))==len(assigned)==9 and
            type(s['spare']) is str and goods-set(assigned)=={s['spare']},'wrong disjoint rooms or unallocated good')
    require(s['recipient'] in ROWS and rooms[s['recipient']]==['h'],'append to the current singleton')
    if s['branch']=='clash':
        require(len(rooms['W'])==2 and s['W_new_funds'] is None,'clash needs the actual W pair and distinct non-W trio owners')
    elif s['branch']=='W-funded-recut':
        require([len(rooms[r]) for r in ROWS]==[3,2,3,1] and s['W_new_funds'] is True,'the improved W trio must actually fund; J keeps the pair, K the trio and B h')
    else: raise ValueError('unrecognised branch')

def refusals(z,raw,docs):
    names=[]
    def no(name,f):
        try: f()
        except (ValueError,KeyError,TypeError): names.append(name); return
        raise ValueError('did not refuse '+name)
    def form(k,x,base):
        check_form({**base,k:x})
    t={'branch':'clash','rows':list(ROWS),'rooms':{'W':['a','b'],'J':['c','d','e'],'K':['h'],'B':['f','g','x']},'physical':list('habcdefgxy'),'recipient':'K','spare':'y','old_literal_EFX':True,'self_floors':dict.fromkeys(ROWS,True),'common_weak_h':True,'all_physical_deletions':True,'nonnegative_additive':True,'W_new_funds':None}
    u={**t,'branch':'W-funded-recut','rooms':{'W':['c','d','e'],'J':['a','b'],'K':['f','g','x'],'B':['h']},'recipient':'B','W_new_funds':True}
    check_form(t);check_form(u)
    for n,k,x in [('old EFX missing','old_literal_EFX',False),('favourite not common','common_weak_h',False),
                  ('a zero-valued deletion omitted','all_physical_deletions',False),('nonnegative additive hypothesis missing','nonnegative_additive',False),
                  ('neighbouring role labels','rows',list('WDKB')),('original B presumed bare','recipient','B'),
                  ('wrong spare','spare','x'),('two spares','rooms',{**t['rooms'],'B':['f','g']}),
                  ('reused physical good','rooms',{**t['rooms'],'B':['f','g','c']}),
                  ('wrong singleton','rooms',{**t['rooms'],'K':['x'],'B':['h','f','g']}),
                  ('funding at another owner','self_floors',dict.fromkeys('WJXB',True)),
                  ('number in place of funding','self_floors',{**t['self_floors'],'J':1}),
                  ('pasted success statement','branch','all funded')]:
        no(n,lambda:form(k,x,t))
    for n,k,x in [('W improves without funding','W_new_funds',False),('W lacks its own marker','self_floors',{**u['self_floors'],'W':False}),
                  ('recut gives a different owner the bank','rooms',{**u['rooms'],'J':u['rooms']['K'],'K':u['rooms']['J']})]:
        no(n,lambda:form(k,x,u))
    for k,v in [('worksheet',22),('book',[2,31]),('rank_only_is_funding',True),('whole_W21',True),('older_general_W2_remains',False),('price_inputs',[0])]:
        no('changed '+k,lambda:check_document_map(canonical({**z,k:v}),docs))
    for a in z['applications']:
        sub=copy.deepcopy(z);sub['applications'].remove(a)
        no('missing '+a['name'],lambda:check_document_map(canonical(sub),docs))
    for n in DOCS:
        no('substituted '+n,lambda:check_document_map(raw,{**docs,n:b'passed\n'}))
    return names

def main():
    require(len(sys.argv)==2 and sys.argv[1] in ('inspect','refusals'),'choose inspect or refusals; no supplied result is accepted')
    z,raw,docs=inspect()
    out={'worksheet':21,'book':[1,31],'result':'conditional hand argument only','source_steps':len(z['steps']),
         'clash_applications':sum(a['kind']=='clash' for a in z['applications']),
         'W_applications_requiring_real_funding':sum(a['require_W_funds_new_trio'] for a in z['applications']),
         'whole_worksheet_checked':False,'price_checks':0}
    if sys.argv[1]=='refusals':out['rejected']=refusals(z,raw,docs)
    sys.stdout.buffer.write(canonical(out))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,TypeError)as e:raise SystemExit('Refused: '+str(e))
