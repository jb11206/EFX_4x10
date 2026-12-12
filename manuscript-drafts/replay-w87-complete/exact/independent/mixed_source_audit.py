"""Independent integer-mask replay of Pro087's mixed-source exclusions.

Run with Python standard library:
    python3 -IB mixed_source_audit.py ../graph_structure/catalogue.json

This verifies the count-free source projection, not price realizability.
It neither reads nor imports source_screen.py.
"""
import json,sys,hashlib,itertools
from collections import Counter
from functools import lru_cache

FULL=(1<<9)-1
SUBSETS={k:tuple(sum(1<<g for g in c) for c in itertools.combinations(range(9),k)) for k in range(10)}
ATOMS=tuple(1<<g for g in range(9))
def atoms(s):return tuple(g for g in range(9) if s>>g&1)
def subheads(s):return tuple(s^(1<<g) for g in atoms(s))
def parse(s):return frozenset(sum(1<<int(g) for g in p) for p in s.split(','))

def count_sources(A,B):
    books=(A,B)
    degrees=tuple(tuple(sum(bool(e&(1<<g)) for e in E) for g in range(9)) for E in books)
    @lru_cache(None)
    def contains_pair(r,s):return any(e&s==e for e in books[r])
    @lru_cache(None)
    def cert_ge(r,x,y):
        # Cancel exactly the same physical goods before any comparison.
        common=x&y;x^=common;y^=common
        X=atoms(x);Y=atoms(y)
        if len(X)<len(Y):return False
        if not Y:return True
        # Maximal sorted injection; equivalent to every matched singleton
        # having strictly larger genuine threshold degree.
        dx=sorted((degrees[r][g] for g in X),reverse=True)[:len(Y)]
        dy=sorted((degrees[r][g] for g in Y),reverse=True)
        if all(a>b for a,b in zip(dx,dy)):return True
        if len(Y)==1 and contains_pair(r,x):return True
        if len(Y)==2 and not contains_pair(r,y) and contains_pair(r,x):return True
        if len(X)==3 and len(Y)==2:
            return any(x^(1<<g) in books[r] and any(degrees[r][g]>degrees[r][h] for h in Y) for g in X)
        return False
    triangles=tuple(t for t in SUBSETS[3] if all(h in A for h in subheads(t)))
    triangle_banks=frozenset(e for e in B if all(e&t for t in triangles))
    @lru_cache(None)
    def two_pairs_exit(t):
        assert t.bit_count()==3 and not contains_pair(0,t)
        return any(not (a&t or b&t or a&b) and all(q not in B or cert_ge(1,b,q) for q in subheads(t)) for a in A for b in B)
    @lru_cache(None)
    def complete_exit(t,basis):
        assert t.bit_count()==3 and not contains_pair(0,t)
        available=FULL^t
        for x in SUBSETS[3]:
            if x&available!=x:continue
            y=available^x
            if not contains_pair(0,x) or not cert_ge(1,y,basis):continue
            if not all(q not in A or cert_ge(0,x,q) for q in subheads(y)):continue
            if not all(q not in B or cert_ge(1,y,q) for q in subheads(x)):continue
            return True
        return False
    survivors=[]
    for ss,vs,ts in [(3,3,3),(3,2,4),(4,2,3)]:
        for s in SUBSETS[ss]:
            if contains_pair(0,s):continue
            for t in SUBSETS[ts]:
                if s&t or contains_pair(0,t):continue
                v=FULL^s^t
                assert v.bit_count()==vs
                if vs==2:
                    if v not in triangle_banks:continue
                elif contains_pair(0,v):continue
                if ts==3 and two_pairs_exit(t):continue
                if ss==3:
                    possible=tuple(e for e in triangle_banks if e&s==e and not contains_pair(0,FULL^e^t))
                    if not possible:continue
                    if ts==3 and (complete_exit(t,v) or all(complete_exit(t,e) for e in possible)):continue
                else:
                    if complete_exit(t,v):continue
                    b_veto=any(not contains_pair(0,FULL^x^t) and not complete_exit(t,x) for x in subheads(s))
                    k_veto=any(not two_pairs_exit(x) and not contains_pair(0,FULL^v^x) for x in subheads(s))
                    if not (b_veto or k_veto):continue
                survivors.append((s,t,v))
    return len(survivors)

raw=open(sys.argv[1],'rb').read();records=json.loads(raw)
selected=[r for r in records if r['repeat']<=1]
result=[];counts=Counter()
for n,r in enumerate(selected):
    A=parse(r['activeA']);B=parse(r['activeB'])
    ca=count_sources(A,B);cb=count_sources(B,A) if ca else None
    result.append([r['activeA'],r['activeB'],ca,cb])
    counts[(r['repeat'],bool(ca and cb))]+=1
print('catalogue_sha256',hashlib.sha256(raw).hexdigest())
print('mixed_and_sparse_records',len(selected))
print('counts',dict(counts))
print('ledger_sha256',hashlib.sha256(json.dumps(result,separators=(',',':')).encode()).hexdigest())
out=sys.argv[2] if len(sys.argv)>2 else 'mixed-source-audit.json'
open(out,'w').write(json.dumps(result,indent=2)+'\n')
assert not any(ca and cb for _,_,ca,cb in result)
