"""Enumerate source forms after the stated price lemmas; no numerical feasibility premise."""
from itertools import combinations
from collections import Counter
from functools import lru_cache
from math import comb

p,q=1,2; I=511;F=I^(p|q)
def bits(X):
    while X:
        x=X&-X; X-=x; yield x

@lru_cache(None)
def parts(X,k):
    return tuple(sum(c) for c in combinations(bits(X),k))

def fail(msg):
    raise ValueError(msg)

def test():
    widths={(r,s,t) for r in range(2,9) for s in range(2,9) for t in range(3,9) if r+s+t==8}
    if widths!={(2,2,4),(2,3,3),(3,2,3)}:fail('width split')
    work=Counter()
    z_three=parts(I,3)
    for P in range(4,F+1,4):
      for Q in range(4,F+1,4):
        a,b=P.bit_count(),Q.bit_count(); n=a+b
        if a<b or n<9: continue
        if a<5 or b<2 or (P&Q).bit_count()<2:fail('geometry')
        work[n,'books']+=1
        for Z in z_three:
            if Z&q:continue  # the veto/old bank contains q outside Z
            if Z&p and Z&P:continue # an A-paid pair would be an old head
            if not Z&p and Q&~Z: continue # an exterior funded inactive triple contains Q
            # At both widths, a disjoint retained/veto pair qy exists with y in Q.
            for y in bits(Q&~Z):
                bank=q|y
                if Z&p==0 or a!=5 or Z!=p|(F^P) or not y&P: fail('retained triple')
                work[n,'marked']=work[n,'marked']+1
                residual=I^(Z|bank)
                # Form I: qy belongs to R + the spare. Choose the remaining good in that triple,
                # and then split off the spare. V is the remaining funded B-room.
                for t in bits(residual):
                    append=bank|t;V=I^(Z|append);W=P^V
                    if V&~P or V.bit_count()!=3 or W.bit_count()!=2 or append!=q|W:fail('I')
                    for e in bits(append):
                        R=append^e
                        for z in bits(V):
                            # Mask words only; the altered owner/price inequalities are the hand argument.
                            dest=(W|z,q|(V^z),Z)
                            if sum(x.bit_count() for x in dest)!=9 or (dest[0]|dest[1]|dest[2])!=I:fail('I physical')
                            work[n,'I']+=1
                # Form II: V equals qy. Choose spare from the four remaining goods, and
                # enumerate every eligible choice of Y, not just a mathematical minimiser.
                K=P&Q
                pairs=tuple(Y for Y in parts(P,2) if Y&K)
                if not any(U&V==0 for U,V in combinations(pairs,2)): fail('two disjoint eligible pairs')
                for e in bits(residual):
                    R=residual^e
                    if P!=R|y|e or R.bit_count()!=3 or y|e not in pairs:fail('II')
                    for Y in pairs:
                        dest=(P^Y,q|Y,Z)
                        if sum(x.bit_count() for x in dest)!=9 or (dest[0]|dest[1]|dest[2])!=I:fail('II physical')
                        work[n,'II']+=1
    return [(n,*[work[n,x] for x in ('books','marked','I','II')]) for n in range(9,15)]

def controls():
    # With only one common mate Y cannot range over two disjoint eligible pairs.
    P=sum([4,8,16,32,64]);Q=4|128|256
    assert P.bit_count()+Q.bit_count()==8 and (P&Q).bit_count()==1
    eligible=[Y for Y in parts(P,2) if Y&Q]
    assert eligible and not any(U&V==0 for U,V in combinations(eligible,2))
    # Two nonnegative disjoint-pair comparisons yield a weak floor, not strict if a good can be free.
    assert min([2,2])==sum([1,1,1,1,0])/2
if __name__=='__main__':
    controls()
    rows=test()
    for n,B,Z,Iwords,IIwords in rows:
        books=sum(comb(7,a)*comb(7,b) for a in range(1,8) for b in range(1,a+1) if a+b==n)
        by_intersection=[(k,comb(7,5)*comb(5,k)*comb(2,n-5-k)) for k in range(2,6) if n in (9,10) and 0<=n-5-k<=2]
        marked=sum(k*m for k,m in by_intersection)
        expected=(books,marked,marked*36,sum(k*m*4*(10-comb(5-k,2)) for k,m in by_intersection))
        if (B,Z,Iwords,IIwords)!=expected:fail(('independent count',n,(B,Z,Iwords,IIwords),expected))
        print(n,B,Z,Iwords,IIwords)
    print('PASS: labelled book and physical recut tests; independent binomial counts agree.')
