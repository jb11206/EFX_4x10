"""Original signed prices, real outside pair rainbows and P-split invariants."""
from boards import *
from functools import lru_cache
def frame(chart):
    c,H,mode,old=chart;r,o=books(c,H,mode)
    for i,rr in enumerate(types(c,H)):
        for atom in atoms:
            yield i,atom,0,True
            yield i,h,atom,True
        for p in allpairs:
            if p in r[i]:yield i,p,h,True
            elif p not in o[i]:yield i,h,p,False
        for tag in rr:
            for n in atoms:
                if n not in rr:yield i,tag,n,False
    yield 0,a,b,True
    if mode!='L':
        for i in I:yield i,h,LL,False
        for tag in (x,y,g,b):
            for H0 in heads[tag|LL]:yield 0,a|b,H0,False
        m=x if mode=='x' else y
        yield 1,m|LL,h,True
        yield 1,m,y if m==x else x,False
    else:
        yield 1,LL,h,True
    if c==x:
        for p,q in combinations(L,2):
            yield 1,h,y|p|q,False
    S=T^(old[1] & T | old[2] & T | old[3] & T)
    yield 0,S,h,True
    for trio in combinations(tuple(t for t in atoms if t&S),3):
        if all(p|q not in ph for p,q in combinations(trio,2)):yield 0,h,sum(trio),False
    yield 0,h,old[0],True
    for i in I:
        if i and old[i]!=h: yield i,old[i],h,True
        for j in I:
            if i!=j:
                for e in heads[old[j]]: yield i,old[i],e,False
def actual_static(c,H,mode):
    r,o=books(c,H,mode)
    # Each physical paid key is actually paid at some row.
    for p in sorted(ph):
        if any(p in d for d in r):continue
        yield tuple((i,p,h,True) for i in I if p in o[i])
    # All genuine a+z mixed types: the isolated triangle bridge
    # already handles the case where every outside pair meets a+z.
    if c==g:
        yield tuple((i,p,h,True) for i in (0,2,3)
                    for p in (b|x,b|y) if p in (r[i]|o[i]))
    # A minimum-cardinality genuinely hot outside one-tag tail
    # can be issued only at the actual xy row, and any lower
    # tag can be replaced by that row's true top tag m.
    m=x if mode=='x' else y
    opposite=y if m==x else x
    for i in (2,3):
        if b|opposite in r[i]|o[i]:
            yield ((0,b|m,h,True),(i,h,b|opposite,False))
    # A physically pair-cold triple and two actually funded
    # disjoint exact pairs at the other two rows give stock.
    for aa in combinations(atoms,3):
        if any(p|q in ph for p,q in combinations(aa,2)):continue
        T0=sum(aa)
        for i in I:
            for j,k in combinations((j for j in I if j!=i),2):
                for p in sorted(r[j]|o[j]):
                    if p&T0:continue
                    for q in sorted(r[k]|o[k]):
                        if q&(T0|p):continue
                        yield ((i,h,T0,False),(j,h,p,False),(k,h,q,False))
    # A real D:a+leaf plus two disjoint outside paid core keys
    # off a give a true three-owner rainbow.
    for i,j in combinations((1,2,3),2):
        for p in sorted(r[i]|o[i]):
            for q in sorted(r[j]|o[j]):
                if p&q or (p|q)&a:continue
                yield ((i,h,p,False),(j,h,q,False))
    # The genuine minimum hot W-target, after orientation,
    # is m+some anonymous labels.  All its smaller outsider
    # tail heads are marker-cold. Any disjoint core two-stock
    # at U,H avoiding m would contradict it.
    def core(works):
        return sorted(p for p in works if not p&(m|LL))
    for p in core(r[2]|o[2]):
        for q in core(r[3]|o[3]):
            if not p&q:
                yield ((2,h,p,False),(3,h,q,False))
    # A shared real D/W pair R can be used by D if it buys
    # every head, or by W if D takes a real expensive head.
    for p in core((r[0]|o[0]) & (r[1]|o[1])):
        for j in (2,3):
            for q in core(r[j]|o[j]):
                if not p&q:
                    yield ((0,h,p,False),(1,h,p,False),(j,h,q,False))
    # Against any two disjoint exact pairs off x, if D's
    # paid reserve cannot buy the hot head, substitute its
    # real b for x and use U:a+x and W:y+z instead.
    if b|g in r[3]|o[3]:
        yield ((0,h,a|y,False),(3,h,b|g,False))
    for j in (2,3):
        if a|g in r[j]|o[j]:
            yield ((0,h,b|y,False),(j,h,a|g,False))
@lru_cache(maxsize=None)
def static_clauses(c,H,mode):
    return tuple(actual_static(c,H,mode))
def actual_clauses(chart):
    c,H,mode,old=chart
    yield from static_clauses(c,H,mode)
    S=T^sum(k&T for k in old[1:])
    # The actual append of the only free label would otherwise finish.
    yield tuple((i,p,old[i],True) for i in (1,2,3)
                for p in heads[S] if p!=old[i])
def wordguards(M,kind):
    for i in I:
        if kind:
            if M[i]==h:continue
            yield i,M[i],h,False
        for j in I:
            if i!=j:
                for g in heads[M[j]]:yield i,M[i],g,False
@lru_cache(maxsize=None)
def line(i,p,q):
    return tuple((int(bool(p&g))-int(bool(q&g)))*int(i==j)
                 for j in I for g in bits)

def build(chart,menu):
    forms=[];ids={};clauses=[]
    def f(i,p,q):
        v=line(i,p,q)
        assert any(v)
        if v not in ids:
            forms.append(v);ids[v]=len(forms)
        return ids[v]
    def sg(k):
        i,p,q,strict=k
        return -f(i,q,p) if strict else f(i,p,q)
    for t in frame(chart):clauses.append([sg(t)])
    for cl in actual_clauses(chart):clauses.append(list(dict.fromkeys(map(sg,cl))))
    for kind,M in menu:
        assert kind in (0,1) and len(M)==4 and all(0<m<2*h for m in M)
        assert sum(m==h for m in M)==1 and sum(M)==(M[0]|M[1]|M[2]|M[3])
        if kind:assert all(m==h or m.bit_count()>=2 for m in M)
        else:assert sum(M)==2*h-1
        clauses.append(list(dict.fromkeys(-f(i,p,q) for i,p,q,_ in wordguards(M,kind))))
    return forms,clauses
