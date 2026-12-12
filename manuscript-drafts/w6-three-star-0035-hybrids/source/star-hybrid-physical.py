"""Original star 0035, both active rows pay the actual common p+r."""
from itertools import combinations as choose, permutations
I=tuple(range(9));p,x,y,*E=I
a,b,c,d,e,f=E; E=tuple(E); H=(9,); rows=tuple(range(4)); A,B,C,D=rows
P=(p,x);Q=(p,y)
def ms(s,t):return tuple(sorted(set(s)-set(t)))
def heads(s):return choose(s,len(s)-1)
def chart(k):
    return ((0,a),(1,b),(2,a),(2,b),(2,c),(2,f),(3,a),(3,c),(3,e),(3,f))[k]
def geo(k):
    k,r=chart(k)
    ga,gb,uc,ud=(
       ((a,b,c),(d,e,f),(a,b),(d,e)),
       ((a,b,c),(a,d,e),(b,c),(d,e)),
       ((a,b,c),(a,d,e),(b,f),(d,f)),
       ((a,b,c),(a,b,d),(c,e),(d,e)))[k]
    za,=ms(E,gb+uc);zb,=ms(E,ga+ud)
    return ga,gb,uc,ud,za,zb
def vect(i,L,R):
    return tuple(((a in L)-(a in R)) if j==i else 0
                 for j in rows for a in range(10))
def catalogue(k,enc,mode='PVK',led=None):
    if led is None:led=[]
    def weak(i,L,R):return enc(vect(i,L,R),True)
    def strict(i,L,R):return enc(vect(i,R,L),False)
    def rec(bucket,c,rr=None):led.append((bucket,rr));return c
    ga,gb,uc,ud,za,zb=geo(k); shape,r=chart(k); EXTRA=(p,r)
    seen=set()
    def fail(rr,partial=False):
        X=set().union(*map(set,rr));assert len(X)==sum(map(len,rr)) and rr.count(H)==1
        assert X<=set(range(10))
        if not partial:assert X==set(range(10))
        return tuple(strict(i,T,rr[i])for i in rows for j in rows if i!=j
                     for T in heads(rr[j]) if T)
    def full(pieces,bucket,fixed=None):
        pieces=tuple(tuple(sorted(s))for s in pieces)
        for rr in permutations(pieces):
            if fixed and any(rr[i]!=s for i,s in fixed):continue
            if rr in seen:continue
            seen.add(rr)
            yield rec(bucket,fail(rr),rr)
    hc=tuple(sorted((x,)+uc));hd=tuple(sorted((y,)+ud))
    for i in rows:
        for u in I:
            yield rec('positive',(strict(i,(u,),()),))
            yield rec('favorite',(strict(i,H,(u,)),))
        for q in choose(I,2):
            yield rec('pair',(weak(i,q,H) if (i,q) in ((A,P),(A,EXTRA),(B,Q),(B,EXTRA)) else strict(i,H,q),))
    for i,X in ((A,ga),(B,gb),(C,hc),(D,hd)):
        yield rec('witness',(weak(i,X,H),))
    for i,X in ((B,ga),(C,ga),(A,gb),(D,gb)):
        yield rec('cold',(strict(i,H,X),))
    for l,Y in [(y,uc),(za,uc),(x,ud),(zb,ud)]:
        for i in (C,D):yield rec('refund-cold',(strict(i,H,(l,)+Y),))
    for i,G,leaf in ((A,ga,x),(B,gb,y)):
        if r in G:
            yield rec('common-atom-pure-refund',(strict(i,H,ms(G,(r,))+(leaf,)),))
    for pad,native,opp,om in ((uc,x,y,za),(ud,y,x,zb)):
        if r in pad:
            for j in (C,D):
                for q0 in (opp,om):
                    refund=(native,q0)+ms(pad,(r,))
                    yield rec('common-atom-hybrid-refund',(strict(j,H,refund),))
    if shape in (0,1):
        extra=ms(E,uc+ud)
        for i in (A,B):yield rec('leftover-cold',(strict(i,H,(p,)+extra),))
    else:
        yield rec('one-sole',(strict(D,H,ga),strict(C,H,gb)))
    if shape==2:
        for i in (C,D):
            for l in (c,e):yield rec('shared-pad-rank',(strict(i,(f,),(l,)),))
    anchors=(ga,gb,hc,hd)
    if 'K' in mode:
        for i,edge in ((A,P),(B,Q)):
            rem=ms(I,edge)
            for U in choose(rem,3):
                for V in choose(ms(rem,U),3):
                    for j,k0 in permutations(ms(rows,(i,)),2):
                        rr=[H]*4;rr[i],rr[j],rr[k0]=edge,U,V
                        z=tuple(strict(a0,H,rr[a0]) for a0 in (i,j,k0))
                        yield rec('native-stock',z+fail(tuple(rr),True),tuple(rr))
    if 'V' in mode:
        for U in anchors:
            for V in anchors:
                if set(U).isdisjoint(V):
                    W=ms(I,U+V)
                    yield from full((U,V,W,H),'two-anchor')
    if 'P' in mode:
        for U in anchors:
            for e0 in (P,Q):
                if not set(U).isdisjoint(e0):continue
                V=ms(I,U+e0)
                yield from full((U,e0,V,H),'native-anchor')
                if 'W' in mode:
                    for m0 in U:
                        for n in V:
                            yield from full((ms(U,(m0,))+(n,),e0,ms(V,(n,))+(m0,),H),'native-anchor-cross')
                if 'S' in mode:
                    for r in V:
                        for a0 in e0:
                            yield from full((U,(a0,r),ms(V,(r,))+(ms(e0,(a0,))[0],),H),'native-anchor-one-cross')
    if 'C' in mode:
        for U in anchors:
            rest=ms(I,U)
            for V in choose(rest,3):
                yield from full((U,V,ms(rest,V),H),'one-anchor-balanced')
    if 'T' in mode:
        for U in (ga,gb,hc,hd):
            rem=ms(I,U)
            if p not in rem:continue
            for V in choose(ms(rem,(p,)),2):
                yield from full((U,(p,)+V,ms(rem,(p,)+V),H),'anchor-centre')
    if 'Y' in mode:
        for U in (ga,gb,hc,hd):
            rem=ms(I,U)
            if p not in rem:continue
            for V in choose(ms(rem,(p,)),1):
                yield from full((U,(p,)+V,ms(rem,(p,)+V),H),'anchor-centre4')
    if 'Z' in mode:
        for U in choose(I,3):
            rem=ms(I,U)
            for V in choose(rem,3):
                W=ms(rem,V)
                for i,j,k0 in permutations(rows,3):
                    rr=[H]*4;rr[i],rr[j],rr[k0]=U,V,W
                    z=tuple(strict(a0,H,rr[a0]) for a0 in (i,j,k0))
                    yield rec('triple-stock',z+fail(tuple(rr),True),tuple(rr))
if __name__=='__main__':
    for k in range(10):print(k,geo(k))
