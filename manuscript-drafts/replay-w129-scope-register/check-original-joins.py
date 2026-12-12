"""Check the original 128-scope map without claiming any numerical proof from linkage."""
from pathlib import Path,PurePosixPath
import argparse,re,json,hashlib,copy
ROOT=Path(__file__).resolve().parent
SEAL='d49aedd6a6985dcba1ee84035d2affd0dc286d6f021ceb16d0da969263d17b62'
SCOPE_FIELDS=('id','kind','edge_counts','description')
def check(ok,why):
    if not ok:raise ValueError(why)
def sha(payload):
    return hashlib.sha256(payload).hexdigest()
def blob(payload):
    return hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()
def locate(note,p):
    q=PurePosixPath(p)
    check(q.parts and not q.is_absolute() and '..' not in q.parts and str(q)==p,'unsafe proof path')
    root=note.resolve()
    result=(root/q).resolve()
    check(root in result.parents and result.is_file(),'missing or escaping ingredient '+p)
    return result
def key(p):
    q=PurePosixPath(p)
    check(q.parts and not q.is_absolute() and '..' not in q.parts and str(q)==p,'unsafe reader index path')
    return p
def ledger_map(text,ledger):
    found={}
    t=re.search(r'\*\*(\d+) of 128 worksheet entries\.\*\*',text)
    check(t,'ledger text')
    for line in text.splitlines():
        m=re.fullmatch(r'\| ([0-9, –-]+) \| (.*)',line)
        if not m:continue
        paths=[]
        for link in re.findall(r'\]\(([^)#\s]+)(?:#[^)]*)?\)',m[2]):
            if '://' in link:continue
            v=list(PurePosixPath(ledger).parts[:-1])
            for seg in PurePosixPath(link).parts:
                if seg=='..':check(v,'relative proof escaped');v.pop()
                elif seg!='.':v.append(seg)
            paths.append(key('/'.join(v)))
        check(paths,'solved row without a local proof')
        for token in m[1].split(','):
            x=re.fullmatch(r'\s*(\d+)(?:[-–](\d+))?\s*',token)
            check(x,'nonintegral worksheet ID')
            a,b=int(x[1]),int(x[2]or x[1])
            check(1<=a<=b<=128,'bad worksheet range')
            for i in range(a,b+1):
                check(i not in found,'duplicate worksheet ID')
                found[i]=paths
    check(len(found)==int(t[1]),'worksheet tally mismatch')
    return found
def verify(index,fixed,note_root=None,ledger=None,require_complete=False):
    q=index['scopes'];m=index['entrance_blobs']
    check(len(q)==len(fixed)==128,'not the 128 original scopes')
    check(index['assembly_scope']['id']==129,'assembly must not count as a worksheet')
    expected={}
    if ledger is not None:
        d=ledger.read_bytes()
        check(blob(d)==index['ledger'],'ledger content does not match the pinned receipt')
        expected=ledger_map(d.decode(), 'manuscript-drafts/reader-case-register/CURRENT-CLOSURES.md')
    solve=set();allpaths=set()
    for i,(item,scope)in enumerate(zip(q,fixed),1):
        check(item['id']==scope['id']==i and all(item[k]==scope[k]for k in SCOPE_FIELDS),'missing, reordered or changed predicate')
        paths=item['evidence']
        check(isinstance(paths,list) and len(paths)==len(set(paths)),'duplicate or malformed source')
        if ledger is not None:check(paths==expected.get(i,[]),'scope admission does not match whole-worksheet ledger')
        for p in paths:allpaths.add(key(p))
        if paths:solve.add(i)
    missing=sorted(set(range(1,129))-solve)
    check(not require_complete or (not missing and ledger is not None and note_root is not None),'unresolved original scopes, or no complete local replay input')
    check(allpaths==set(m),'missing or unused proof entrance')
    for p,expected_blob in m.items():
        check(bool(re.fullmatch('[a-f0-9]{40}',expected_blob)),'bad content identity')
        if note_root is not None:check(blob(locate(note_root,p).read_bytes())==expected_blob,'reader evidence bytes changed '+p)
    return sorted(solve),missing
def mutated(index,fixed):
    trials=[]
    for change in (
      lambda v:v['scopes'][1].update(id=1),
      lambda v:v['scopes'][0].update(description='changed'),
      lambda v:v['scopes'][0]['evidence'].append('../different-proof.md'),
      lambda v:v['scopes'][0]['evidence'].clear(),
      lambda v:v['assembly_scope'].update(id=128)):
        x=copy.deepcopy(index);change(x);trials.append(x)
    for x in trials:
        try:verify(x,fixed)
        except ValueError:continue
        raise ValueError('accepted a changed scope record')
    return len(trials)
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('index',type=Path)
    a.add_argument('--reader-root',type=Path)
    a.add_argument('--ledger',type=Path)
    a.add_argument('--require-complete',action='store_true')
    args=a.parse_args()
    physical=(ROOT/'fixed-original-scopes.json').read_bytes()
    check(sha(physical)==SEAL,'original scope list changed')
    scopes=json.loads(physical);index=json.loads(args.index.read_bytes())
    accepted,missing=verify(index,scopes,args.reader_root,args.ledger,args.require_complete)
    print('Reader links pinned:',len(accepted),'/128; outstanding IDs:',missing)
    print('Negative controls rejected:',mutated(index,scopes))
