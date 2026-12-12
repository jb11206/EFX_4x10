"""Independent finite checks for the five-edge and wide-cover dispatch geometry."""
from itertools import combinations
G=tuple(range(9)); E=tuple(frozenset(x) for x in combinations(G,2))
T=tuple(frozenset(x) for x in combinations(G,3))
hit=lambda graph,S:all(edge&S for edge in graph)
covers=lambda graph:any(hit(graph,S) for S in T)
matching3=lambda F:any(len(set.union(*map(set,group)))==6 for group in combinations(F,3))
triangle=lambda F:any(all(frozenset(e) in F for e in combinations(V,2)) for V in T)
P=(frozenset({0,1}),frozenset({2,3}))
tri=(frozenset({0,1}),frozenset({0,2}),frozenset({1,2}))
assert len([e for e in E if e&{0,1}])==15
assert len([e for e in E if e&{0}])==8
assert len([e for e in E if e&{0,1,2}])==21
quiet_checked=0
for rest in combinations([e for e in E if e not in P],3):
    F=P+rest
    if triangle(F) or matching3(F):continue
    quiet_checked+=1
    assert covers(F)
assert quiet_checked>0
admissible_no_three=0
for rest in combinations([e for e in E if e not in tri],2):
    F=tri+rest
    if covers(F):continue
    admissible_no_three+=1
    e,f=rest
    assert len(e|f)==4 and not (e|f)&{0,1,2}
assert admissible_no_three==45
def priority(a,b,c):
    return (a, (not a and b), (not a and not b and c), not(a or b or c))
for i in range(8):
    assert sum(priority(bool(i&1),bool(i&2),bool(i&4)))==1
assert priority(False,False,False)[-1]  # W127 original complement gate, before proving empty
print('PASS: five-edge labelled matching/triangle refinements, cover bounds, and all eight ordered truth rows')
print(f'Triangle-free max-two matching cases with fixed matching: {quiet_checked}; detached outside two-edge triangle cases: {admissible_no_three}')
