"""Canonical anonymous-label and actual-keeper roles; no numeric valuation search."""
from itertools import combinations,permutations
a,b,x,y,z,u,v,w,t,h=(1<<j for j in range(10))
L=(u,v,w,t); tags=x|y|z; T=h-1
bits=(a,b,x,y,z,u,v,w,t,h)
atoms=bits[:-1]
heads=tuple(tuple(m^e for e in bits if m&e) for m in range(2*h))
I=range(4) # A,W,C,D
allpairs=tuple(i|j for i,j in combinations(atoms,2))
keys=(a|y,)+tuple(c|l for c in (a,b) for l in L)
P=(1,2,3)

def relabel(m,f):
    return (m&~sum(L))|sum(q for p,q in zip(L,f) if p&m)
perms=tuple(permutations(L))

def relabel_holes(holes,pi):return tuple(sorted(relabel(e,pi) for e in holes))

def books(holes):
    A=({a|e for e in atoms if e!=a}|{b|x,x|z})-set(holes)
    W=({b|e for e in atoms if e not in (a,b)}|{x|y,y|z})-set(holes)
    AO=set()
    WO={a|b}
    if any(e&b for e in holes):
        A.discard(a|y)
        if (a|y) not in holes:
            AO.add(a|y);WO.add(a|y)
    return (A,W,{a|z,a|b},{b|y}),(AO,WO,set(),{a|b})

def no_apair(m, r):
    return all(m&p!=p for p in r)

def ok(m,i,r,o):
    k=m.bit_count()
    if k<2 or k>4:return False
    if k==2:return m in r[i]|o[i]
    if not m&(a|b) and (m&tags).bit_count()<2:return False
    return no_apair(m,r[0])

def charts():
    k5={tuple(sorted(v|j for j in L)) for v in (a,b)}
    H={min(relabel_holes(hs,f) for f in perms)
       for hs in combinations(keys,4) if tuple(sorted(hs)) not in k5}
    ans=set()
    for holes in H:
        r,o=books(holes)
        fix=[f for f in perms if relabel_holes(holes,f)==holes]
        def add(old,typ):
            ans.add((holes,min(tuple(relabel(m,f) for m in old) for f in fix),typ))
        for k in (1,2,3):
            for ls in combinations(L,k):
                K=b|sum(ls); U=T^(K|a|z)
                if not ok(K,1,r,o):continue
                for f in L:
                    if U&f:add((U^f,K,a|z,h),'main')
        cold=[j for j in atoms if j!=a and a|j not in r[0]]
        assert len(cold)<=4
        for k in (2,3,4):
            for dd in combinations(cold,k):
                G=a|sum(dd)
                for i,j in combinations(P,2):
                    avail=T^G
                    for first in range(1,h):
                        if first&avail!=first:continue
                        second=avail^first
                        if not (ok(first,i,r,o) and ok(second,j,r,o)):continue
                        for f in atoms:
                            if G&f:
                                old=[G^f,h,h,h];old[i]=first;old[j]=second
                                add(tuple(old),'a-in-pool')
                for i,j in permutations(P,2):
                    if not ok(G,i,r,o):continue
                    avail=T^G
                    for K in range(1,h):
                        if K&avail!=K or not ok(K,j,r,o):continue
                        U=avail^K
                        if U.bit_count()<3 or not no_apair(U,r[0]):continue
                        for f in atoms:
                            if not U&f:continue
                            D=U^f
                            if not (D&b or (D&tags).bit_count()>=2):continue
                            old=[D,h,h,h];old[i]=G;old[j]=K
                            add(tuple(old),'a-in-continuing')
    return sorted(ans)

if __name__=='__main__':
    from collections import Counter
    C=charts()
    print(len(C),Counter(typ for _,_,typ in C))
    print(Counter((hs,typ) for hs,_,typ in C))
