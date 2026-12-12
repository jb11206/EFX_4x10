"""Physical stock partition supplement; it never calls a rank table a valuation."""
from collections import Counter
from itertools import combinations
F=frozenset(range(7));v=7
shares=[frozenset(t) for k in (1,2,3) for t in combinations(F,k)]
def tag(B,a,X,V,s):
    # Five tests give a outside B and B in the live pure source bank.
    assert a not in B and X.isdisjoint(V) and {a,s}.isdisjoint(X|V)
    assert len(X)+len(V)==6 and X|V|{a,s}==F|{v}
    if v in X:
        if not B<=V: return 'omission'
        if len(V)==2:return 'pure-pair'
        assert len(V) in (3,4)
        return f'in-{len(B)}-{len(V)}'
    if not B<=X:return 'omission'
    if v==s:
        # See README §2. Old V pure, avoids a and each b; its non-W owner
        # cannot fund it. We assert physically both omissions at every width.
        assert V<=F-{a} and not V&B and len(V) in (2,3,4)
        return f'free-v-{len(V)}'
    assert v in V and s not in B and not (V & B)
    return f'out-{len(B)}-{len(V)}'

def census():
    z=Counter()
    for B in shares:
        for a in F-B:
            # Number of admissible actual, labelled u-share sets for this fixed
            # W choice. If only its own side has size 3 we change nominations
            # BEFORE taking any source and thus work with the mirrored B=3.
            weight=sum(a in A and not A<=B and not B<=A and
                       (len(B)==3 or len(A)<=2) for A in shares)
            left=F|{v}; left=left-{a}
            for s in left:
                for k in (2,3,4):
                    for T in combinations(left-{s},k):
                        X=frozenset(T);V=left-X-{s}
                        z[tag(B,a,X,V,s)]+=weight
    return dict(sorted(z.items()))
if __name__=='__main__':
    import json
    from pathlib import Path
    c=census()
    assert c==json.loads(Path(__file__).with_name('STOCK-CENSUS.json').read_text())
    assert set(c)==({'omission','pure-pair'}|{f'free-v-{k}' for k in (2,3,4)}|
      {f'in-{b}-{k}' for b in (1,2,3) for k in (3,4)}|
      {f'out-{b}-{k}' for b in (1,2,3) for k in (2,3,4) if b<=6-k})
    print('Physical labelled share/room/spare positions (not price-realizability):',sum(c.values()),
          '; free-v excluded:',sum(c[f'free-v-{k}'] for k in (2,3,4)))
