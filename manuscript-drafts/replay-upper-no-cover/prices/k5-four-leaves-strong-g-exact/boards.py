"""Physical old D-deficits in the two distinct four-hole skeletons."""
from itertools import combinations,permutations
a,b,g,x,y,u,v,w,t,h=(1<<j for j in range(10))
L=(u,v,w,t); tags=(g,x,y); T=h-1
bits=(a,b,g,x,y,u,v,w,t,h); atoms=bits[:-1]
heads=tuple(tuple(m^b for b in bits if m&b) for m in range(2*h))
I=range(4)
allpairs=tuple(i|j for i,j in combinations(atoms,2))
perms=tuple(permutations(L))
def perm(m,f):return (m&~sum(L))|sum(y for x,y in zip(L,f) if m&x)
def names(s):
    return ((a,b),(g,x),(g,y)) if s==1 else ((a,b),(x,y),(a,t))
def books(s):
    ph={a|j for j in atoms if j!=a}|{g|x,g|y,x|y,b|x,b|y}
    if s==1:
        ph.add(b|g)
        D={a|b,a|x,a|y,b|x,b|y}|{a|u for u in L}
        X={g|x,x|y,g|y};Y={g|y}
    else:
        ph.add(b|t)
        D={a|b,b|t,a|g}|{a|u for u in L}
        X={x|y,b|x,b|y,g|x,g|y};Y={a|t}
    yes=(D,X,Y,set())
    ranks=names(s)
    opt=tuple(({p for p in ph if p&sum(ranks[j])} if j<3 else ph)-yes[j] for j in I)

    opt=list(opt)
    opt[2]=opt[2]-{x|y}
    opt[3]=opt[3]-{x|y,a|b}-{a|v for v in L}
    return yes,tuple(opt)

def valid(i,K,s,r,o):
    n=K.bit_count()
    if n==2:return K in r[i]|o[i]
    return n in (3,4) and all(K&e!=e for e in r[0])

def charts():
    out=set()
    for s in (1,):
        r,o=books(s)
        perms_=[p for p in perms if s==1 or p[-1]==t]
        for i,j in combinations((1,2,3),2):
            for K in range(1,h):
                if not valid(i,K,s,r,o):continue
                for J in range(1,h):
                    if K&J or not valid(j,J,s,r,o):continue
                    U=T^(K|J)
                    if U.bit_count() not in (3,4,5) or any(U&e==e for e in r[0]):continue
                    for f in atoms:
                        if U&f:
                            old=[U^f,h,h,h];old[i]=K;old[j]=J
                            out.add((s,min(tuple(perm(m,p) for m in old) for p in perms_)))
    return sorted(out)
if __name__=='__main__':
    from collections import Counter
    C=charts();print(len(C),Counter(s for s,_ in C))
