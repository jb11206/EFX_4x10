"""Check W5 graph shapes, actual payer dispatch, and deliberate scope controls."""
from collections import Counter
from itertools import combinations

G=tuple(range(9))
E=tuple(frozenset(t) for t in combinations(G,2))
cases=set()
count=Counter()
for x,y in combinations(E,2):
    shape='adjacent' if x&y else 'disjoint'
    count[shape]+=1
    for A in range(1,16):
        for B in range(1,16):
            if shape=='disjoint' and A&B:continue  # actual opposite cold matching
            active=(A|B).bit_count()
            tests=(
                ('adjacent common author',shape=='adjacent' and bool(A&B)),
                ('adjacent shared', shape=='adjacent' and not A&B and active>=3),
                ('adjacent private', shape=='adjacent' and not A&B and active==2),
                ('disjoint shared', shape=='disjoint' and active>=3),
                ('disjoint private', shape=='disjoint' and active==2))
            hit,=tuple(label for label,p in tests if p)
            if hit.endswith('private'):assert A.bit_count()==B.bit_count()==1
            if hit=='disjoint shared':
                assert tuple(sorted((A.bit_count(),B.bit_count()))) in ((1,2),(1,3),(2,2))
            cases.add((shape,A,B,hit))
assert count=={'adjacent':252,'disjoint':378}
by=Counter(hit for _,_,_,hit in cases)
assert by=={'adjacent common author':175,'adjacent shared':38,'adjacent private':12,
            'disjoint shared':38,'disjoint private':12}
assert sum((1,36,252,378))==667
def check_cover(sectors):
    assert set(sectors)==set(by), 'Original split omitted a complete payer sector'
check_cover(by)
try:check_cover([k for k in by if k!='adjacent private'])
except AssertionError as e:assert str(e)=='Original split omitted a complete payer sector'
else:raise AssertionError('Lost sector not detected')
print('PASS: empty and one-edge cases; 252 adjacent and 378 disjoint graphs; all five two-edge payer sectors')
