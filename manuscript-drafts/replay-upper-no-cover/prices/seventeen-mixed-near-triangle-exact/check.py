"""Stdlib integer replay for the remaining exact-seventeen mixed near-triangle charts.

Coordinate order: four labelled rows A,W,C,D, each on
a,b,x,y,z,l0,l1,l2,l3,h. True positive literal nonnegative head tests.
A room mask identifies actual physical goods (including zero deletion).
"""
from pathlib import Path
from itertools import combinations
import json

root = Path(__file__).resolve().parent
bits = tuple(1 << j for j in range(10))
a,b,x,y,z,*L,H = bits
T = H-1
G = range(10)
I = range(4)
N = 40
pairs = tuple(i|j for i,j in combinations(bits[:-1],2))
heads = tuple(tuple(m ^ u for u in bits if m & u) for m in range(2*H))


# A missing anonymous edge is determined up to a common physical
# relabelling by whether its leaf is in W's actual old room, is
# the actual free label, or is another label in A's old receipt.
CHARTS = tuple((k, hole) for k in (1,2,3)
               for hole in (a|y,) + tuple(t|L[j] for t in (a,b)
                                                for j in (0,k) + ((k+1,) if k<3 else ())))

def build(chart, menu):
    assert chart in CHARTS
    k, hole = chart
    forms, fc, stock = [], {}, []

    def term(i,m,n,strict=False):
        assert i in I and 0<=m<2*H and 0<=n<2*H and m!=n
        f=tuple(((int(bool(m&g))-int(bool(n&g)))*int(i==j))
                for j in I for g in bits)
        if f not in fc:
            forms.append(f)
            fc[f]=len(forms)
        return -fc[f] if strict else fc[f]

    def good(i,m,n,strict=False):
        stock.append([term(i,n,m,True) if strict else term(i,m,n)])

    def guards(P, kind):
        for i in I:
            if kind and P[i]==H:
                continue
            if kind:
                yield i,P[i],H
            for j in I:
                if i!=j:
                    for t in heads[P[j]]:
                        yield i,P[i],t

    paid=(
        {a|u for u in bits[:-1] if u!=a}|{x|b,x|z},
        {b|u for u in bits[:-1] if u not in (a,b)}|{x|y,y|z},
        {a|z,a|b},
        {b|y},
    )
    for i in I:
        for b0 in bits[:-1]:
            good(i,b0,0,True)
            good(i,H,b0,True)
        for pack in pairs:
            # The sole physical missing key is cold everywhere.
            if pack==hole:
                good(i,H,pack)
                continue
            if pack==a|b and i in (1,3):
                continue
            # When W loses an anonymous b-spoke its cap ten no
            # longer bars a+y at W. Neither price sign at either
            # rich owner is asserted in that whole chart.
            if pack==a|y and (hole&b) and i in (0,1):
                continue
            if pack in paid[i]:
                good(i,pack,H,True)
            else:
                good(i,H,pack)
    for i,top,next_ in ((0,a,x),(1,b,y),(2,a,b)):
        good(i,top,next_)
        for u in bits[:-1]:
            if u not in (top,next_):
                good(i,next_,u)
    good(2,b,z,True)
    for i in I:
        for tag in (x,y,z):
            good(i,H,tag|sum(L))
    for i,top,tag in ((0,a,x),(1,b,y),(2,a,z),(3,b,y)):
        good(i,top,tag|sum(L),True)

    # Physical chart: W takes the first k anonymous labels, and the
    # next actual anonymous label is unassigned in the predecessor.
    K=b|sum(L[:k])
    pool=T^(K|a|z)
    old=(pool^L[k],K,a|z,H)
    good(0,H,old[0],True)
    good(1,K,H,True)
    for i,u,v in guards(old,0):
        good(i,u,v)

    for kind,packets in menu:
        assert kind==0 or kind==1
        assert len(packets)==4 and all(0 < u < 2*H for u in packets)
        assert sum(packets)==(packets[0]|packets[1]|packets[2]|packets[3])
        assert sum(u==H for u in packets)==1
        if not kind:
            assert sum(packets)==2*H-1
        else:
            assert all(u==H or u.bit_count()>=2 for u in packets)
        # Any such full literal map or ordinary three-stock contradicts
        # the standing bad hypothesis. For a three-stock the bare marker
        # row is not checked, only the three actual funded recipients.
        block=[term(i,u,v,True) for i,u,v in guards(packets,kind)]
        stock.append(list(dict.fromkeys(block)))
    return forms,stock


def inspect(chart, menu, data):
    f,stock=build(chart,menu)
    f.extend(tuple(v) for v in data['forms'])
    assert len(set(f))==len(f)
    assert all(len(v)==N and any(v) and all(type(c) is int for c in v) for v in f)
    for ls, weights in data['farkas']:
        assert len(set(ls))==len(ls) and len(ls)==len(weights)
        assert all(type(i) is int and 0<abs(i)<=len(f) for i in ls)
        assert all(type(w) is int and w>0 for w in weights)
        assert any(i<0 for i in ls)
        assert all(sum((w if i>0 else -w)*f[abs(i)-1][j]
                       for i,w in zip(ls,weights))==0 for j in range(N))
        stock.append([-i for i in ls])
    clauses={j+1:c for j,c in enumerate(stock)}
    seen=len(stock)
    for line in data['rup']:
        j,clause,hints=line
        assert j>seen and all(0<abs(i)<=len(f) for i in clause)
        seen=j
        values={-v for v in clause}
        assert len(values)==len(clause)
        conflict=any(-v in values for v in values)
        for h in hints:
            assert not conflict and 0<h<j and h in clauses
            q=clauses[h]
            if any(v in values for v in q):
                continue
            usable=set(v for v in q if -v not in values)
            assert len(usable)<=1
            if not usable:
                conflict=True
            else:
                values |= usable
        assert conflict
        clauses[j]=clause
    assert data['rup'] and not data['rup'][-1][1]
    print(chart,len(menu),len(data['farkas']),len(data['rup']))


if __name__=='__main__':
    menu=json.loads((root/'menu.json').read_text())
    assert len(menu)==len(CHARTS)
    for n,(chart,m) in enumerate(zip(CHARTS,menu),1):
        inspect(chart,m,json.loads((root/f'proof{n}.json').read_text()))
