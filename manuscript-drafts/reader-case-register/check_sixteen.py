"""Optional finite sanity check, distinct from the price and priority argument."""
import itertools as it
import math
from collections import Counter
I=range(9); C=frozenset([0,1,2])
def edge(x,y): return tuple(sorted((x,y)))
ALL=set(it.combinations(I,2)); possible=sorted(e for e in ALL if C & set(e))
assert len(possible)==21
def classify(E,a,x):
    assert len(E)==16 and len(C)==3 and edge(a,x) in E and a in C and x not in C
    assert all(C & set(e) for e in E)
    b,c=sorted(C-{a}); L=set(I)-C-{x}
    K=lambda h:{y for y in L if edge(h,y) in E}
    if K(b) and K(c): return 'positive'
    if not K(c): b,c=c,b
    assert not K(b) and K(c)==L
    assert E=={e for e in ALL if a in e or c in e}|{edge(b,x)}
    return 'zero'
def main():
    ct=Counter()
    for omitted in it.combinations(possible,5):
        E=set(possible)-set(omitted);ct['graphs']+=1
        for e in E:
            a,*rest=[t for t in e if t in C]
            if rest: continue
            x=next(t for t in e if t not in C)
            ct[classify(E,a,x)]+=1
    assert ct['graphs']==math.comb(21,16)
    assert ct['positive']+ct['zero']==18*math.comb(20,15)
    # Oriented empty hub determines the graph, without using classify().
    assert ct['zero']==3*6*2
    E={e for e in ALL if 0 in e or 2 in e}|{(1,3)}
    assert classify(E,0,3)=='zero'
    for mut in [E-{(2,8)}, E-{(2,8)}|{(4,8)}, E-{(0,3)}|{(1,8)}]:
        try: classify(mut,0,3)
        except AssertionError: pass
        else: raise AssertionError('mutated admission was not rejected')
    print('PASS:',ct['graphs'],'fixed-cover graphs;',ct['positive'],'positive and',ct['zero'],'zero crossing orientations; three invalid admissions rejected.')
if __name__=='__main__': 
    if not __debug__: raise RuntimeError('assertions must be enabled')
    main()
