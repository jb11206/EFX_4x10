"""Independent integer-mask replay of the full Pro087 source-narrowing pipeline.

No reference generator or screen is imported. Input: directory containing
catalogue.json and the four published physical-placement ledgers.

python3 -IB enhanced_source_audit.py ../graph_structure

All comparisons are sufficient actual-price implications. The output is a
necessary support/source frontier, never a set of feasible bad profiles.
"""
import json,sys,itertools,hashlib
from pathlib import Path
from collections import Counter
from functools import lru_cache

FULL=511
SUBSETS={k:tuple(sum(1<<g for g in c) for c in itertools.combinations(range(9),k)) for k in range(10)}
def atoms(s):return tuple(g for g in range(9) if s>>g&1)
def head_masks(s):return tuple(s^(1<<g) for g in atoms(s))
def parse_word(s):return sum(1<<int(g) for g in s)
def parse_book(s):return frozenset(parse_word(e) for e in s.split(','))
def word(s):return ''.join(map(str,atoms(s)))

class Prices:
    def __init__(self,A,B):
        self.books=(A,B)
        self.degree=tuple(tuple(sum(bool(e&(1<<g)) for e in E) for g in range(9)) for E in self.books)
    @lru_cache(None)
    def paid(self,r,s):return any(e&s==e for e in self.books[r])
    @lru_cache(None)
    def ge(self,r,x,y):
        common=x&y;x^=common;y^=common
        X=atoms(x);Y=atoms(y)
        if len(X)<len(Y):return False
        if not Y:return True
        dx=sorted((self.degree[r][g] for g in X),reverse=True)[:len(Y)]
        dy=sorted((self.degree[r][g] for g in Y),reverse=True)
        if all(a>b for a,b in zip(dx,dy)):return True
        if len(Y)==1 and self.paid(r,x):return True
        if len(Y)==2 and not self.paid(r,y) and self.paid(r,x):return True
        if len(X)==3 and len(Y)==2:
            return any(x^(1<<g) in self.books[r] and any(self.degree[r][g]>self.degree[r][h] for h in Y) for g in X)
        return False
    def gt(self,r,x,y):return x!=y and self.ge(r,x,y)
    @lru_cache(None)
    def two_pairs(self,t):
        assert t.bit_count()==3 and not self.paid(0,t)
        A,B=self.books
        return any(not (a&t or b&t or a&b) and all(q not in B or self.ge(1,b,q) for q in head_masks(t)) for a in A for b in B)
    @lru_cache(None)
    def complete(self,t,basis):
        assert t.bit_count()==3 and not self.paid(0,t)
        A,B=self.books;available=FULL^t
        for x in SUBSETS[3]:
            if x&available!=x:continue
            y=available^x
            if not self.paid(0,x) or not self.ge(1,y,basis):continue
            if not all(q not in A or self.ge(0,x,q) for q in head_masks(y)):continue
            if not all(q not in B or self.ge(1,y,q) for q in head_masks(x)):continue
            return True
        return False
    def sources(self):
        A,B=self.books
        triangles=tuple(t for t in SUBSETS[3] if all(h in A for h in head_masks(t)))
        banks=frozenset(e for e in B if all(e&t for t in triangles))
        survivors=[]
        for ss,vs,ts in [(3,3,3),(3,2,4),(4,2,3)]:
            for s in SUBSETS[ss]:
                if self.paid(0,s):continue
                for t in SUBSETS[ts]:
                    if s&t or self.paid(0,t):continue
                    v=FULL^s^t
                    assert v.bit_count()==vs
                    if vs==2:
                        if v not in banks:continue
                    elif self.paid(0,v):continue
                    if ts==3 and self.two_pairs(t):continue
                    if ss==3:
                        possible=tuple(e for e in banks if e&s==e and not self.paid(0,FULL^e^t))
                        if not possible:continue
                        if ts==3 and (self.complete(t,v) or all(self.complete(t,e) for e in possible)):continue
                    else:
                        if self.complete(t,v):continue
                        bveto=any(not self.paid(0,FULL^x^t) and not self.complete(t,x) for x in head_masks(s))
                        kveto=any(not self.two_pairs(x) and not self.paid(0,FULL^v^x) for x in head_masks(s))
                        if not (bveto or kveto):continue
                    survivors.append((s,t,v))
        return sorted(survivors,key=lambda x:tuple(word(z) for z in x))

def has_match(A,B,sector):
    return any(a&sector==a and b&sector==b and not a&b for a in A for b in B)

def engines(rec):
    A=parse_book(rec['activeA']);B=parse_book(rec['activeB'])
    return {'A':Prices(A,B),'B':Prices(B,A)}

def base_stage(records):
    out=[]
    for index,r in enumerate(records):
        ori=[]
        for label,p in engines(r).items():
            sources=p.sources()
            if not sources:break
            words=[]
            for s,t,v in sources:
                bank='shared' if v.bit_count()==2 and v in p.books[0] else ('private' if v.bit_count()==2 else 'triple')
                words.append({'S':word(s),'V':word(v),'T':word(t),'bank':bank})
            ori.append({'nominee':label,'placements':words})
        if len(ori)==2:
            out.append({'catalogue_index':index,'activeA':r['activeA'],'activeB':r['activeB'],'orientations':ori})
    return out

def escrow_stage(records):
    out=[]
    for r in records:
        ori=[]
        for o in r['orientations']:
            p=engines(r)[o['nominee']];A,B=p.books;union=A|B;words=[]
            for w in o['placements']:
                s,v,t=(parse_word(w[k]) for k in ('S','V','T'))
                if (s.bit_count(),v.bit_count(),t.bit_count())==(3,2,4):continue
                new=dict(w)
                if w['bank']=='shared':
                    if any(e&s==e or e&t==e for e in union):continue
                    if has_match(A,B,v|s):continue
                    xs=[]
                    for x in atoms(s):
                        if any((1<<x)|(1<<y) in union for y in atoms(t)):continue
                        if has_match(A,B,v|t|(1<<x)):continue
                        xs.append(str(x))
                    if not xs:continue
                    new['voucher_complement_choices']=xs
                words.append(new)
            ori.append({'nominee':o['nominee'],'placements':words})
        if all(o['placements'] for o in ori):out.append(dict(r,orientations=ori))
    return out

def spare_stage(records):
    out=[]
    for r in records:
        ps=engines(r);ori=[]
        for o in r['orientations']:
            p=ps[o['nominee']];A,B=p.books;words=[]
            for w in o['placements']:
                s,v,t=(parse_word(w[k]) for k in ('S','V','T'))
                choices=[]
                for g in atoms(s):
                    u=s^(1<<g)
                    if s.bit_count()==3 and any(p.degree[0][g]>p.degree[0][h] for h in atoms(u)):continue
                    if any(p.gt(0,1<<h,u) for h in range(9)):continue
                    if any(p.gt(0,h,u) for target in (v,t) for h in head_masks(target)):continue
                    if any(p.gt(1,h,v) for target in (u,t) for h in head_masks(target)):continue
                    extra={}
                    if w['bank']=='shared':
                        if p.gt(0,t,u) or p.gt(1,t,v):continue
                        if any(p.degree[0][g]>p.degree[0][h] for h in atoms(u)):continue
                        xs=[x for x in w['voucher_complement_choices'] if x!=str(g)]
                        if any((1<<g)|(1<<y) in A for y in atoms(t)):xs=[]
                        if not xs:continue
                        if any(p.gt(0,h,u) for h in head_masks(t|(1<<g))):continue
                        extra['voucher_complement_choices']=xs
                    choices.append({'g':str(g),'U':word(u),**extra})
                if choices:words.append(dict(w,actual_spare_candidates=choices))
            ori.append({'nominee':o['nominee'],'placements':words})
        if all(o['placements'] for o in ori):out.append(dict(r,orientations=ori))
    return out

def reciprocity_stage(records):
    out=[]
    for r in records:
        ps=engines(r);ori=[]
        for o in r['orientations']:
            p=ps[o['nominee']];A,B=p.books;words=[]
            for w in o['placements']:
                s,v,t=(parse_word(w[k]) for k in ('S','V','T'))
                private_cross=any(e&s and e&v and e not in B for e in A)
                new=dict(w)
                if s.bit_count()==3:
                    if private_cross:continue
                    choices=[z for z in w['actual_spare_candidates'] if not any((1<<int(z['g']))|(1<<q) in A for q in atoms(v))]
                    if not choices:continue
                    new['actual_spare_candidates']=choices
                elif w['bank']=='private' and private_cross:
                    xs=[str(x) for x in atoms(s) if not p.two_pairs(s^(1<<x)) and not p.paid(0,FULL^v^(s^(1<<x)))]
                    if not xs:continue
                    new['forced_K_veto_complement_choices']=xs
                words.append(new)
            ori.append({'nominee':o['nominee'],'placements':words})
        if all(o['placements'] for o in ori):out.append(dict(r,orientations=ori))
    return out

directory=Path(sys.argv[1])
raw=(directory/'catalogue.json').read_bytes();records=json.loads(raw)
assert len(records)==3119
report={'catalogue_sha256':hashlib.sha256(raw).hexdigest(),'stages':[]}
for name,fn in [('base',base_stage),('escrow',escrow_stage),('spare',spare_stage),('reciprocity',reciprocity_stage)]:
    records=fn(records)
    ref=(directory/(name+'-source-placements.json')).read_bytes()
    published=json.loads(ref)
    assert records==published,(name,'independent physical ledger differs')
    row={'stage':name,'support_count':len(records),'published_file_sha256':hashlib.sha256(ref).hexdigest(),'exact_ledger_equal':True}
    report['stages'].append(row)
    print(json.dumps(row),flush=True)
counts=Counter()
for r in records:
    for o in r['orientations']:
        for w in o['placements']:
            counts[(len(w['S']),len(w['V']),len(w['T']),w['bank'])]+=len(w['actual_spare_candidates'])
report['final_source_spare_counts']=[(list(k),v) for k,v in sorted(counts.items())]
report['final_source_spare_total']=sum(counts.values())
print(json.dumps(report,indent=2))
Path(__file__).with_name('enhanced-source-audit.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
