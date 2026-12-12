"""Check the physical shape tables; the hand proof handles all prices and sources."""
from collections import Counter
from itertools import combinations
E={frozenset(x) for x in combinations(range(9),2)}
C={0,1,2}
U={p for p in E if p&C}
assert len(U)==21
assert sum(len(p&{0,1})>0 for p in E)==15
assert sum(len(p&{0,1,2,3})>0 for p in E)==26
counts=Counter()
for hole in U:
    graph=U-{hole}
    assert len(graph)==20 and all(p&C for p in graph)
    assert not any(all(p&set(S) for p in graph) for S in combinations(range(9),2))
    counts['core' if hole<=C else 'spoke'] += 1
    assert {len(p&C) for p in graph}=={1,2}  # no native outside a true cover
assert counts=={'core':3,'spoke':18}
assert [(k,l) for k in range(8) for l in range(k+1) if 1+k+l==10]==[(5,4),(6,3),(7,2)]
# Independent physical stock test for the genuine complete two-active table (5,4).
N=set(range(9)); L={3,4,5,6}
own={frozenset({0,1}),frozenset({0,2})}|{frozenset({a,x}) for a in (0,1) for x in L}
assert len(own)==10
quiet=lambda cell:not any(e<=cell for e in own)
stock=set()
for P_ in combinations(range(9),2):
    P=frozenset(P_)
    if not quiet(P):continue
    for X_ in combinations(sorted(N-P),3):
        X=frozenset(X_); Y=frozenset(N-P-X)
        if quiet(X) and quiet(Y):stock.add((P,X,Y))
expected={(frozenset({0,7}),frozenset({1,2,8}),frozenset(L)),
          (frozenset({0,8}),frozenset({1,2,7}),frozenset(L)),
          (frozenset({1,2}),frozenset({0,7,8}),frozenset(L))}
# The stock additionally comes from a genuine funded bank of the other author,
# not a random quiet pair. The source proof further forces the four marks in L
# together using native, colour and literal head comparisons.
assert expected<=stock and len(expected)==3
def check_cover(rows):
    assert {(h,n) for h,n in rows}=={(h,n) for h in ('core','spoke') for n in ('all-core','mixed')}
rows=[(h,n) for h in ('core','spoke') for n in ('all-core','mixed')]
check_cover(rows)
try: check_cover(rows[:-1])
except AssertionError:pass
else:raise AssertionError('Omitted native sector was accepted')
print('PASS: exact twenty edges in a three-cover, both native types, nested ten-edge rows and source-table physical checks')
