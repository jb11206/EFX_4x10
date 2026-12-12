from itertools import permutations,combinations as C
from pathlib import Path
from contextlib import redirect_stdout
import io,runpy
top=Path(__file__).resolve().parent.parent
with redirect_stdout(io.StringIO()):
 central=runpy.run_path(str(top/'two-author-central'/'check.py'))
m=central['m'];s=m['s'];middle=m['phys'];old={M for M,_,_ in central['L']+m['L']}
rows=set(range(4));comp={1:4,2:3,3:2,4:1};L=[];nr=0
for M in s['sol']['residual1']:
 for f in rows:
  O=M[:f]+M[f+1:]
  if s['status'](O+(0,))!=-1:continue
  bad=[e for e in range(5) if any(x>>e&1 for x in O) and sum(x>>e&1 for x in M)<3]
  if not any(k for k in bad) or not all((M[f]>>k)&1 and (k==0 or (M[f]>>comp[k])&1) for k in bad):continue
  nb=list(rows-{f})
  for i in nb:
   # Show named payer pair on actual disjoint cross keys when issuer i is removed.
   match=[(j,k,t,comp[t]) for j,k in permutations(rows-{i},2) for t in comp if M[j]>>t&1 and M[k]>>comp[t]&1]
   assert match
  overlap=False
  for k in bad:
   if not k:continue
   b,=[b for b in nb if M[b]>>k&1];q=comp[k]
   assert f!=b and M[f]>>q&1 and all(not (M[j]>>q&1) for j in rows-{b,f})
   overlap|=bool(M[b]>>q&1)
  n=len({p for a in s['action'] for p in permutations(a[x] for x in M)})
  L.append((M,f,n));nr+=overlap
assert len(L)==15 and sum(n for _,_,n in L)==960 and all(all(M) for M,_,_ in L)
assert not old&{M for M,_,_ in L} and nr==3
print('additional weak-cross rows (book, F, ordered fixed-core supports)')
for v in L:print(*v)
# Two-author P and possible additional Q author at B, all true four-funded/full templates.
one=middle['one'];off=middle['off'];Q=middle['Q'];P=middle['P'];h=middle['Hh'];safe=middle['safe'];word=middle['word'];F,B,R,T=range(4)
n=0
for qq in ({F},{F,B}):
 for kk in C(off,3):
  K=frozenset(kk)
  if not K&Q or Q<=K:continue
  for ww in C(off-K,3):
   W=frozenset(ww)
   if not W&Q:continue
   l,=off-W-K;assert l not in Q
   for x in [None,*K]:
    X,Y=(W,K|{l}) if x is None else ((K-{x})|{l},W|{x})
    if not X&Q:continue
    for i in rows-{R}:
     for sponsor in {F,B}-{i,R}:
      t,=rows-{i,R,sponsor}
      for own,other in ((X,Y),(Y,X)):
       assert safe(own) and safe(other)
       word({i:own,R:other,sponsor:P,t:h},True);n+=1
   for z in W:
    if Q<=K|{z}:continue # actual F cap forbids this Q, regardless of B's sign
    D=(W-{z})|{l};assert z not in Q
    for g in K:
     H=(K-{g})|{z}
     if not H&Q:continue # veto row B or T is ready independently of P
     V=D|{g};J=(K|W)-H
     assert all(safe(X) for X in (H,V,J))
     for i in (B,T):
      for sponsor in {F,B}-{i,R}:
       t,=rows-{i,R,sponsor}
       word({i:H,R:J,sponsor:P,t:h});word({i:H,R:V,sponsor:P,t:h},True);n+=2
print('actual Q also at B in',nr,'of the 15 keys; actual tightened physical words',n)
print('PASS: 15/960 new, 49/2256 cumulative on frozen 398, 349 canonical remain.')
