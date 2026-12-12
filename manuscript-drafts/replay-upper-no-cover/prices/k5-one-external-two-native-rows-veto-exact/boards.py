"""The one-physical-external-type K5 skeleton with two true xy owners."""
from itertools import combinations, permutations
a,b,g,x,y,u,v,w,t,h=(1<<j for j in range(10))
L=(u,v,w,t);T=h-1
bits=(a,b,g,x,y,u,v,w,t,h);atoms=bits[:-1]
heads=tuple(tuple(m^e for e in bits if m&e) for m in range(2*h))
I=range(4)
ranks=((a,b),(x,y),(a,x),(x,y)) # D,W,U,V
allpairs=tuple(i|j for i,j in combinations(atoms,2))
ph={a|j for j in atoms if j!=a}|{b|g,b|x,b|y,g|x,g|y,x|y}
true=( {a|b,a|g,b|g}|{a|j for j in L}, {x|y}, {a|x,a|g}, {x|y} )
optional=tuple(({e for e in ph if e&sum(n)}-true[i])
                           -({a|j for j in L}|{a|b} if i==2 else set())
                           for i,n in enumerate(ranks))
def perm(m,f):return (m&~sum(L))|sum(q for p,q in zip(L,f) if m&p)
def charts():
    out=set()
    for p,q in ((x,y),(y,x)):
        for other in range(0,h):
            if other&~(b|sum(L)):continue
            J=q|other
            if not 2<=J.bit_count()<=4:continue
            if J.bit_count()==2 and J not in true[1]|optional[1]:continue
            if J.bit_count()>2 and any(J&e==e for e in true[0]):continue
            S=T^(J|a|g)
            assert S&p
            if not 3<=S.bit_count()<=5 or any(S&e==e for e in true[0]):continue
            for f in atoms:
                if S&f:
                    old=(S^f,J,a|g,h)
                    for issuer in (1,2,3):
                        for head in heads[S]:
                            if head.bit_count()==2 and head not in true[issuer]|optional[issuer]:
                                continue
                            o,veto=min((tuple(perm(m,g) for m in old),perm(head,g))
                                       for g in permutations(L))
                            out.add((o,issuer,veto))
    return sorted(out)
if __name__=='__main__':print('charts',len(charts()))
