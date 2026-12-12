# Exact necessary no-full diamond support books and relaxed rank freeze.
# Standard library only. Run: python3 -I -S count-exact5-diamond-relaxed-rank-census.py
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product

V = range(4)
EDGE = ((0,1),(0,2),(0,3),(1,2),(1,3))
BIT = {p: 1<<j for j,p in enumerate(EDGE)}
perm = list(permutations(V))
def pair(x,y): return tuple(sorted((x,y)))
def support(m): return {p for p in EDGE if m & BIT[p]}
def threshold(m):
    e, s = support(m), set(V)
    while s:
        v = next((x for x in s if sum(pair(x,y) in e for y in s if x!=y)
                  in (0,len(s)-1)),None)
        if v is None: return False
        s.remove(v)
    return True

def ranks(m):
    e = support(m)
    r = {(x,y) for x,y in permutations(V,2)
         if any(pair(x,z) in e and pair(y,z) not in e for z in V if z not in (x,y))}
    while True:
        t = r | {(x,z) for x,y in r for yt,z in r if y==yt}
        if t==r:
            assert all(x!=y for x,y in r)
            return r
        r=t

masks = [m for m in range(32) if threshold(m)]
assert tuple(masks)==(0,1,2,3,4,5,6,7,8,9,10,11,15,16,17,20,21,23,24,25,27,29,31)
R = {m:ranks(m) for m in masks}
EXT = {m:[o for o in perm if all(o.index(x)<o.index(y) for x,y in R[m])] for m in masks}
AUT = ((0,1,2,3),(1,0,2,3),(0,1,3,2),(1,0,3,2))
TRANS = [{m:sum(BIT[pair(o[x],o[y])] for x,y in support(m)) for m in masks} for o in AUT]
MATCH = [(p,q) for p,q in permutations(EDGE,2) if not set(p)&set(q)]

def fixed(B):
    old,new=False,False
    for f,i,j in permutations(V,3):
        z=next(z for z in V if z not in (f,i,j))
        for P in EDGE:
            if not B[f]&BIT[P]: continue
            Q=tuple(sorted(set(V)-set(P)))
            if not all((p,q) in R[B[f]] for p in P for q in Q):continue
            if any(all((g,p) in R[B[k]] for k,g in zip((i,j),order) for p in P)
                   for order in (Q,Q[::-1])):
                new=True
                if Q in BIT and B[z]&BIT[P] and B[i]&BIT[Q] and B[j]&BIT[Q]:
                    old=True
    return old,new

def by_rank(B, ranks, keepers):
    inv=[{g:i for i,g in enumerate(r)} for r in ranks]
    for f in keepers:
        P=pair(*ranks[f][:2])
        if P not in BIT or not B[f]&BIT[P]: continue
        x,y=ranks[f][2:]
        X={i for i in V if i!=f and inv[i][x]<min(inv[i][p] for p in P)}
        Y={i for i in V if i!=f and inv[i][y]<min(inv[i][p] for p in P)}
        if X and Y and len(X|Y)>=2:return True
    return False

C=Counter(); adaptive=[]; conditional=[]
for B in combinations_with_replacement(masks,4):
    if 31 in B or sum(bool(m) for m in B)<3 or B[0]|B[1]|B[2]|B[3]!=31:continue
    if B>min(tuple(sorted(f[m] for m in B)) for f in TRANS):continue
    holders={(i,j) for P,Q in MATCH for i,j in permutations(V,2) if B[i]&BIT[P] and B[j]&BIT[Q]}
    if not holders:continue
    indispensable=[i for i in V if all(i in ij for ij in holders)]
    if not indispensable:
        old,new=fixed(B)
        assert not old or new
        if old:C['old double-shared']+=1
        elif new:C['new fixed']+=1
        elif all(by_rank(B,T,V) for T in product(*(EXT[m] for m in B))):
            C['new adaptive']+=1;adaptive.append(B)
        else:C['all-ready residual']+=1
    elif len(indispensable)==1:
        if all(by_rank(B,T,indispensable) for T in product(*(EXT[m] for m in B))):
            C['one-indisp conditional']+=1;conditional.append(B)
        else:C['one-indisp other']+=1
    else:C['two-indisp separate']+=1

assert C=={'old double-shared':53, 'new fixed':71, 'new adaptive':19,
           'all-ready residual':1188, 'one-indisp conditional':8,
           'one-indisp other':397, 'two-indisp separate':30}, C
print(dict(sorted(C.items())))
print('new adaptive books:',adaptive)
print('sole indispensable keeper conditional books:',conditional)

