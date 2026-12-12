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
        X={g|x,x|y};Y={g|y}
    else:
        ph.add(b|t)
        D={a|b,b|t,a|g}|{a|u for u in L}
        X={x|y,b|x,b|y,g|x,g|y};Y={a|t}
    yes=(D,X,Y,set())
    ranks=names(s)
    opt=tuple(({p for p in ph if p&sum(ranks[j])} if j<3 else ph)-yes[j] for j in I)
    opt=list(opt);opt[3]={p for p in ph if p&(a|t)}
    return yes,tuple(opt)

def valid(i,K,s,r,o):
    n=K.bit_count()
    if n==2:return K in r[i]|o[i]
    return n in (3,4) and all(K&e!=e for e in r[0])

def charts():
    out=set()
    for l,k in ((x,y),(y,x)):
        S=t|l|u|v
        for free in (t,l,u,v):
            for J in (2,3):
                old=[b|k,S^free,h,h]
                old[J]=a|g|w
                out.add((2,l,k,tuple(old)))
    return sorted(out)
if __name__=='__main__':
    from collections import Counter
    C=charts();print(len(C),Counter(chart[0] for chart in C))
