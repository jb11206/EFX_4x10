"""Exactly the three-hole real scalar licence clauses; no hidden shape promises."""
from boards import *

def frame(chart):
    holes,old,typ=chart
    r,o=books(holes)
    for i in I:
        for g in atoms:
            yield i,g,0,True
            yield i,h,g,True
        for e in allpairs:
            if e in r[i]:yield i,e,h,True
            elif e not in o[i]:yield i,h,e,False
    for i,v,s in ((0,a,x),(1,b,y),(2,a,b)):
        yield i,v,s,False
        for g in atoms:
            if g not in (v,s):yield i,s,g,False
    yield 2,b,z,True
    for i in I:
        for tag in (x,y,z):yield i,h,tag|sum(L),False
    for i,v,tag in ((0,a,x),(1,b,y),(2,a,z),(3,b,y)):
        yield i,v,tag|sum(L),True
    yield 0,h,old[0],True
    for i in I:
        if i and old[i]!=h:yield i,old[i],h,True
        for j in I:
            if i!=j:
                for g in heads[old[j]]:yield i,old[i],g,False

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
