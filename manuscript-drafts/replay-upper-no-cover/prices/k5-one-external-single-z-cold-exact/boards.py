"""Physical actual single-xy-owner K5 residual, with proved hot/cold modes."""
from itertools import combinations,permutations
a,b,g,x,y,u,v,w,t,h=(1<<j for j in range(10))
L=(u,v,w,t); LL=sum(L);T=h-1
bits=(a,b,g,x,y,u,v,w,t,h);atoms=bits[:-1];I=range(4)
heads=tuple(tuple(m^e for e in bits if m&e) for m in range(2*h))
allpairs=tuple(i|j for i,j in combinations(atoms,2))
ph={a|j for j in atoms if j!=a}|{b|g,b|x,b|y,g|x,g|y,x|y}
perms=tuple(permutations(L)); al={a|k for k in L}
def perm(m,f):return (m&~LL)|sum(q for p,q in zip(L,f) if m&p)
def types(c,H):
    return ((a,b),(x,y),(a,c),(() if not H else (a,H)))
def books(c,H,mode):
    D={a|b,a|g,b|g}|al
    V={x|y}|({b|x,b|y} if mode=='L' else set())
    yes=(D,V,{a|c},set() if not H else {a|H})
    ranks=types(c,H)
    optional=[]
    for i,rr in enumerate(ranks):
        k=({e for e in ph if e&sum(rr)}-yes[i]) if rr else set()
        if i:k-=al
        if mode=='L' and i!=1:k={p for p in k if p&(a|g)}
        optional.append(k)
    return yes,tuple(optional)
def valid(i,M,r,o):
    d=M.bit_count()
    if d==2:return M in r[i]|o[i]
    return d in (3,4) and all(M&p!=p for p in r[0])
def charts():
    out=set()
    for c in (g,):
        for mode in (('x','y') if c==x else ('x',)):
            for H in ((0,b,g,x,y) if c==x else (0,b,g)):
                r,o=books(c,H,mode)
                for i,j in combinations((1,2,3),2):
                    for K in range(1,h):
                        if not valid(i,K,r,o):continue
                        for J in range(1,h):
                            if K&J or not valid(j,J,r,o):continue
                            S=T^(K|J)
                            if not 3<=S.bit_count()<=5 or any(S&p==p for p in r[0]):continue
                            for free in atoms:
                                if not free&S:continue
                                old=[S^free,h,h,h];old[i]=K;old[j]=J
                                out.add((c,H,mode,min(tuple(perm(m,p) for m in old) for p in perms)))
    return sorted(out)
if __name__=='__main__':
    from collections import Counter
    C=charts();print(len(C),Counter(q[2] for q in C))
