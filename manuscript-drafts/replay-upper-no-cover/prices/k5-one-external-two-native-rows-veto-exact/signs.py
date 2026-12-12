"""Real-price signed inequalities and literal scopes for the P-split charts."""
from boards import *
def frame(chart):
    old,issuer,veto=chart
    for i in I:
        for atom in atoms:
            yield i,atom,0,True
            yield i,h,atom,True
        for e in allpairs:
            if e in true[i]:yield i,e,h,True
            elif e not in optional[i]:yield i,h,e,False
        p,q=ranks[i]
        for m in atoms:
            if m not in (p,q):
                yield i,p,m,False
                yield i,q,m,False
        yield i,h,sum(L),False
    yield 0,a,b,True
    for mark in (b,g,x,y):
        for T0 in heads[mark|sum(L)]:
            yield 0,a|b,T0,False
    S=T^(old[1]|old[2])
    yield 0,S,h,True
    yield issuer,veto,old[issuer],True
    for comp in combinations(tuple(j for j in atoms if j&S),3):
        if all(p|q not in ph for p,q in combinations(comp,2)):
            yield 0,h,sum(comp),False
    for i in (1,2,3):
        for p,q in combinations(L,2):
            yield i,h,g|p|q,False
            yield i,h,b|p|q,False
    yield 0,h,old[0],True
    for i in I:
        if i and old[i]!=h:yield i,old[i],h,True
        for j in I:
            if i!=j:
                for v in heads[old[j]]:yield i,old[i],v,False
def wordguards(M,kind):
    for i in I:
        if kind:
            if M[i]==h:continue
            yield i,M[i],h,False
        for j in I:
            if i!=j:
                for g in heads[M[j]]:yield i,M[i],g,False
def build(chart, menu):
    forms=[]; ids={}; clauses=[]
    def f(i,r,s):
        v=tuple((int(bool(r&g))-int(bool(s&g)))*int(i==j)
                for j in I for g in bits)
        assert any(v)
        if v not in ids:
            forms.append(v);ids[v]=len(forms)
        return ids[v]
    for i,r,s,strict in frame(chart):
        clauses.append([-f(i,s,r) if strict else f(i,r,s)])
    for kind,M in menu:
        assert kind in (0,1) and len(M)==4
        assert all(0<m<2*h for m in M) and sum(m==h for m in M)==1
        assert sum(M)==(M[0]|M[1]|M[2]|M[3])
        if kind:assert all(m==h or m.bit_count()>=2 for m in M)
        else:assert sum(M)==2*h-1
        clauses.append(list(dict.fromkeys(-f(i,r,s) for i,r,s,_ in wordguards(M,kind))))
    return forms,clauses
