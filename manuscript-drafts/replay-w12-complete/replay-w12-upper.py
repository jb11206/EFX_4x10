#!/usr/bin/env python3
"""Physical check of the final upper-bound hand reduction; no price solver."""
from itertools import combinations,permutations
from collections import Counter
from pathlib import Path
import hashlib
O=frozenset(range(9)); a,b,c=0,1,2; L=frozenset(range(3,9)); K=O-L
def pair(x,y):return frozenset((x,y))
def choose(S,k):return map(frozenset,combinations(sorted(S),k))
def stocks(S,T,rich):
  core=((a,b),a,S) if rich==0 else ((b,c),c,T)
  return {frozenset(core[0])}|{pair(core[1],x) for x in L}|{pair(b,x) for x in core[2]}
def physical_splice(S,T,nonexclusive=False):
    A,B=(stocks(S,T,i) for i in range(2));Sparse=set(choose(K,2))
    if nonexclusive:Sparse|={pair(a,min(S))}
    def permitted(i,U):
        if len(U)==2:return U in (B if i==1 else Sparse)
        return not U<=L and not any(e<=U for e in A)
    # B,C,D may be either continuing owner; the actual two funded rooms are
    # named in ascending physical-agent order only (both room assignments retained).
    cells=Counter();leaves=0;outs=0
    for R in choose({1,2,3},2):
     i,j=sorted(R)
     for w in range(3,6):
      for U in choose(O,w):
       if any(e<=U for e in A):continue
       for k in range(2,5):
        if not 2<=9-w-k<=4:continue
        for X in choose(O-U,k):
         Y=O-U-X
         if not permitted(i,X) or not permitted(j,Y):continue
         # Each free label stays on its actual physical chart.
         cells[w]+=1;leaves+=len(U)
         if not U<=L:outs+=1
         elif not nonexclusive:
          assert all(len(U-{z})<=4 and U-{z}<=L for z in U)
    return cells,leaves,outs
def stockwords(S,T):
  A,B=(stocks(S,T,i) for i in range(2));C=pair(a,c)
  def good(W,owners):
    assert len(W)==3 and all(W[i].isdisjoint(W[j]) for i,j in combinations(range(3),2))
    assert len(set(owners))==3
    for j,u in enumerate(W):
      if u<=L:assert len(u) in (3,4) and all(len(u-{g})<=3 for g in u)
      elif owners[j]<2:assert u in (A,B)[owners[j]]
      else:assert u==C and owners[j]==2
    return 1
  total=0
  for k in (3,4):
    for holder in (0,1):
     hi,other=(S,T) if holder==0 else (T,S)
     # The three dearest leaves are exactly hi. Every possible fourth label is tested.
     for extras in choose(other,k-3):
      R=hi|extras;y=min(other-R)
      total+=good((R,pair(b,y),C),(holder,1-holder,2))
    for R in choose(L,k):
     for j in (2,3):
      x,y=sorted(L-R)[:2];total+=good((pair(a,x),pair(c,y),R),(0,1,j))
  return total
def four_core_hole_check():
  # Four-core frame from the native dominance proof. P,Q are actually present.
  # Examine every missing-edge set allowed by q>=21; do not assume a numerical
  # sample of valuations establishes existence of the frame.
  P=frozenset((0,1));Q=frozenset((2,3));V=frozenset(range(4,9))
  all_edges={(i,j) for i,j in combinations(range(9),2) if i<4}
  may_miss=sorted(all_edges-{(0,1),(2,3)})
  counts=Counter();crosses=0
  for k in range(6):
   for holes in combinations(may_miss,k):
    H=all_edges-set(holes)
    mates={v:{t for t in V if (v,t) in H} for v in range(4)}
    if not all(mates.values()):continue # other three centres already give a cover
    counts[26-k]+=1
    for p in P:
     for q in Q:
      if (p,q) not in H:continue
      i=next(iter(P-{p}));j=next(iter(Q-{q}))
      assert any(u!=v for u in mates[i] for v in mates[j]);crosses+=1
  return counts,crosses
def main():
 assert __debug__
 d=Path(__file__).resolve().parent/'mathematics/upper-twenty'
 assert hashlib.sha256((d/'proof.md').read_bytes()).hexdigest()=='7c4e059b08eb2d0a839ce56cd1bb561592dfa4946f5438c9a313d701918df0d4'
 # Upper case: every labelled core is genuinely three-cover; omitting its centre
 # requires six exterior neighbours, so a different 3-cover is impossible.
 assert len({frozenset(e for e in choose(O,2) if e&k) for k in choose(O,3)})==84
 H,crosses=four_core_hole_check();assert set(H)==set(range(21,27));print('No-three-cover derived four-core frames, necessary candidates by union size',sorted(H.items()),'; every one of',crosses,'present cross edges has two spare exterior representatives')
 S0=min(choose(L,3),key=sorted);C0,leaves0,missing=physical_splice(S0,L-S0);assert missing==0
 totals=Counter();n=goods=words=0
 for S in choose(L,3):
    T=L-S;w=stockwords(S,T);assert w;words+=w
    C,leaves,bad=physical_splice(S,T);assert C==C0 and leaves==leaves0 and bad==0;totals.update(C);goods+=leaves;n+=1
 assert n==20 and goods>0 and set(totals)=={3,4,5}
 # A genuine semantic check of the source licence: allow one of A's exclusive
 # exterior spokes at a sparse owner. The original structural inference now fails.
 _,_,weakened=physical_splice(S0,L-S0,True);assert weakened>0
 print('84 labelled full 21-edge three-core graphs; all 20 complementary labelled 3+3 splits per fixed core')
 print('Physical funded-stock words across shared-leaf splits',words)
 print('Surviving necessary room assignments by padded width',sorted(totals.items()),'; original free-label placements',goods,'; non-pure appended rooms',0)
 print('Negative licence control: one additional sparse outer spoke admits',weakened,'non-pure source room assignments')
if __name__=='__main__':main()
