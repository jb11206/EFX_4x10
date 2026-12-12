"""Supplementary finite verifications of graph geometry and the positive/zero cutter distinction."""
import itertools
from collections import Counter
F=range(7)
all_spokes={(h,x) for h in range(2) for x in F}

def linked(spokes):
    if not spokes:return False
    edges=list(spokes); reached={edges[0]}
    while True:
        new={e for e in edges if any(e[0]!=r[0] and e[1]!=r[1] for r in reached)}
        if new<=reached:return len(reached)==len(edges)
        reached.update(new)

def geometry():
    count=Counter()
    for omitted in (None,*sorted(all_spokes)):
        S=sorted(all_spokes-({omitted} if omitted is not None else set()))
        n=len(S)+1
        count[n,'graphs']+=1
        for size in range(3,8):
            for M in itertools.combinations(F,size):
                if not linked({s for s in S if s[1] in M}):
                    raise ValueError(('disconnected complement',omitted,M))
                count[n,'connected']+=1
        # If row A is cold on the centre edge its paid spokes cannot contain disjoint
        # spokes at distinct hubs: their two sums equal the centre + exterior pair sums.
        # With weak books, every other globally paid spoke must be paid by row B.
        for mask in range(1,1<<len(S)):
            A={s for i,s in enumerate(S) if (mask>>i)&1}
            a0={x for h,x in A if h==0};a1={x for h,x in A if h==1}
            if a0 and a1 and (len(a0|a1)>1):continue
            B=set(S)-A
            if max(1+sum(s[0]==h for s in B) for h in range(2))<7:
                raise ValueError(('low other-row degree',n,A))
            count[n,'coldbooks']+=1
    # Boundary: two absent spokes can disconnect the disjointness graph.
    if not any(not linked({s for s in all_spokes-set(pair) if s[1] in (0,1,2)})
               for pair in itertools.combinations(all_spokes,2)):raise ValueError('missing boundary control')
    for n,g,c in [(14,14,196),(15,1,261)]:
        if [count[n,k] for k in ('graphs','connected','coldbooks')]!=[g,99*g,g*c]:raise ValueError('scope mismatch')
    return count

cuts=[bin(x).count('1') for x in range(32)]
def good_head(values,scores,l,r):
    return all(scores[l]>=scores[r^(1<<g)] for g in range(5) if r>>g&1)
def cutter():
    n=0;fails_without=0;nontrivial_example=None
    for v in itertools.product(range(5),repeat=5):
        scores=[sum(v[g] for g in range(5) if s>>g&1) for s in range(32)]
        ranked=[]
        for l in range(16): # last good on the right; equivalent unordered physical cuts once
            r=l^31
            if scores[l]>scores[r]:l,r=r,l
            key=(scores[l],-cuts[r] if scores[l]!=scores[r] else 0)
            ranked.append((key,l,r))
        opt=max(k for k,l,r in ranked)
        for k,l,r in ranked:
            if k[0]!=opt[0]:continue
            both=good_head(v,scores,l,r) and good_head(v,scores,r,l)
            if k==opt and not both: raise ValueError(('bad tie break',v,k,l,r))
            if not both:
                fails_without+=1
                if k[0]>max(v) and 2<=cuts[l]<=3: nontrivial_example=(v,l,r)
        n+=1
    if nontrivial_example is None:raise ValueError('strict-floor negative control did not exercise zeros')
    return n,fails_without,nontrivial_example
if __name__=='__main__':
    c=geometry()
    print('edges graphs tested-complements cold-centre-allowable-books')
    for n in (14,15): print(n,*[c[n,k] for k in ('graphs','connected','coldbooks')])
    n,k,ex=cutter()
    print('cutter tuples',n,'unrefined bad cuts',k,'example (prices, lower and richer masks)',ex)
