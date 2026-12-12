"""Independent mixed-book census using the automorphisms of the repeating row.

No graph canonicalizer or catalogue-generation code is imported. Equal degree
classes in a threshold graph are true or false twin classes, hence its full
automorphism group permits every permutation inside each degree class.
The pairwise-intersecting book is a star or triangle, so its orbit is exactly
its centre class and neighbour-class counts, or its triangle-class counts.

python3 -IB mixed_census_audit.py ../graph_structure/catalogue.json
"""
import json,sys,itertools,hashlib
N=frozenset(range(9))
PAIRS=tuple(frozenset(c) for c in itertools.combinations(N,2))
def degrees(E):return {g:sum(g in e for e in E) for g in N}
def repeat(E):return any(not a&b for a in E for b in E)
def count_cover(E):
    for k in range(1,5):
        if any(all(set(c)&e for e in E) for c in itertools.combinations(N,k)):return k
    raise AssertionError('Union of two two-cover graphs has no four-cover')
def key(A,B):
    assert repeat(A) and not repeat(B)
    deg=degrees(A);n=len(A);m=max(deg.values())
    classes=tuple(frozenset(g for g in N if deg[g]==k) for k in sorted(set(deg.values())))
    counts=lambda X:tuple(len(X&C) for C in classes)
    common=set(N)
    for e in B:common&=e
    if len(B)==1:
        signature=('edge',counts(next(iter(B))))
    elif common:
        assert len(common)==1
        c=next(iter(common));neighbors=frozenset(g for e in B for g in e if g!=c)
        signature=('star',next(i for i,C in enumerate(classes) if c in C),counts(neighbors))
    else:
        H=frozenset(g for e in B for g in e)
        assert len(B)==len(H)==3
        signature=('triangle',counts(H))
    return (n,n-m,2*m-n-1,signature)

intersecting=set()
for c in N:
    others=tuple(N-{c})
    for size in range(1,9):
        for leaves in itertools.combinations(others,size):
            intersecting.add(frozenset(frozenset((c,x)) for x in leaves))
for H in itertools.combinations(N,3):
    intersecting.add(frozenset(frozenset(e) for e in itertools.combinations(H,2)))
assert len(intersecting)==2343
generated=set()
for d in range(1,5):
    for s in range(8-d):
        if 1+2*d+s>10:continue
        A=frozenset([frozenset((0,1))]+[frozenset((u,x)) for u in (0,1) for x in range(2,2+d)]+[frozenset((0,x)) for x in range(2+d,2+d+s)])
        if not repeat(A):continue
        for B in intersecting:
            if len(A|B)!=11:continue
            if count_cover(A|B)!=3:continue
            generated.add(key(A,B))

raw=open(sys.argv[1],'rb').read();records=json.loads(raw)
def parse(s):return frozenset(frozenset(map(int,e)) for e in s.split(','))
read=set()
for r in records:
    if r['repeat']!=1:continue
    A=parse(r['activeA']);B=parse(r['activeB'])
    if not repeat(A):A,B=B,A
    assert len(A|B)==11 and count_cover(A|B)==3
    assert key(A,B) not in read
    read.add(key(A,B))
print('catalogue_sha256',hashlib.sha256(raw).hexdigest())
print('generated_mixed_orbits',len(generated))
print('catalogue_mixed_orbits',len(read))
print('missing',len(generated-read),'extra',len(read-generated))
assert generated==read
print('PASS: exact orbit-key bijection')
