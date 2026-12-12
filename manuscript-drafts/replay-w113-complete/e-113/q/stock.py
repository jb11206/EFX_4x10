"""Finite conditional consequences on the ACTUAL labelled source and offer. No assumed owner for an unknown aggregate edge."""
from itertools import combinations as C
from functools import lru_cache
H=512
def bits(z):return tuple(1<<g for g in range(10)if z>>g&1)
def hd(z):return tuple(z^g for g in bits(z))
def make(E,r,cl):
 # A source fixes units and clauses; a unit on an impossible branch is still valid. Keep the two classes separately if both appear.
 hot=[set()for _ in range(4)];cold=[{0}for _ in range(4)];out=set();rows=[[]for _ in range(4)]
 for i,a,b in r:
  if a==H: cold[i].add(b)
  if b==H: hot[i].add(a)
  if a!=b:rows[i].append((a,b))
 # Strong propagation is deliberately restricted to ordinary stocks of width at most 5 and signed translated comparisons.
 for iteration in range(6):
  change=False
  for i in range(4):
   for a,b in rows[i]:
    if not (a|b)&H:
     spare=511^(a|b);z=spare
     while True:
      x=a|z;y=b|z
      if y in hot[i] and x not in hot[i]:hot[i].add(x);change=True
      if x in cold[i]and y not in cold[i]:cold[i].add(y);change=True
      if not z:break
      z=(z-1)&spare
   for c in cl:
    # units only resulting from literal thermal disjunctions; other signs not guessed.
    if not all(a==H or b==H for _,a,b in c):continue
    alive=[(k,a,b)for k,a,b in c if not ((a==H and b in hot[k])or(b==H and a in cold[k]))]
    if len(alive)==1:
     k,a,b=alive[0];target,go=(b,cold[k])if a==H else(a,hot[k])
     if target not in go:go.add(target);change=True
  # The necessary hypothetical stock is paid by actual j,k and (hypothetically) i.
  # Subsets beyond width four cannot be one of two disjoint banks of minimum width 2 when the candidate has at least two; omitting possible coupons only weakens the deduction.
  for i in range(4):
   cc=cold[i]
   for j,k in C([z for z in range(4)if z!=i],2):
    B=[a for a in hot[j]if a<512 and 2<=a.bit_count()<=4 and all(z in cc and z in cold[k]for z in hd(a))]
    F=[a for a in hot[k]if a<512 and 2<=a.bit_count()<=4 and all(z in cc and z in cold[j]for z in hd(a))]
    for rem in {511^(a|b)for a in B for b in F if not a&b}:
     V=rem
     while V:
      if V not in cc and 2<=V.bit_count() and all(z in cold[j]and z in cold[k]for z in hd(V)):cc.add(V);change=True
      V=(V-1)&rem
  if not change:break
 for i in range(4):
  for v in cold[i]:
   if v and v<H:out.add((i,H,v))
  # minimal hot only saves representation, inferences used larger hot packets above by monotonicity.
  for v in hot[i]:
   if v and v<H and not any(u in hot[i]for u in hd(v)):out.add((i,v,H))
 return out
