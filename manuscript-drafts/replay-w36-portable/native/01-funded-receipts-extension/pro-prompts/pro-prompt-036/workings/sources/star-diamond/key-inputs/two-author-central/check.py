from pathlib import Path
from itertools import permutations, combinations as C
from contextlib import redirect_stdout
import io,runpy
top=Path(__file__).resolve().parent.parent
with redirect_stdout(io.StringIO()):
 m=runpy.run_path(str(top/'majority-live-reserve'/'check.py'))
s=m['s'];F,B,R,T=range(4);rows=set(range(4));pay={F,B};off=m['off'];h=m['h'];P=m['P'];word=m['checkword']
L=[]
for M in s['sol']['residual1']:
 for i in rows:
  O=M[:i]+M[i+1:]
  if s['status'](O+(0,))!=-1:continue
  bad=[e for e in range(5) if any(x>>e&1 for x in O) and sum(x>>e&1 for x in M)<3]
  if bad==[0] and M[i]&1:
   assert sum(x&1 for x in M)==2
   n=len({p for a in s['action'] for p in permutations(a[x] for x in M)})
   L.append((M,i,n))
assert len(L)==9 and sum(z for _,_,z in L)==480 and all(all(M) for M,_,_ in L)
assert not ({M for M,_,_ in L}&{M for M,_,_ in m['L']})
print('nine additional canonical (F is index 0..3; last entry fixed-core labelled size):')
for item in L:print(*item)
sizes=[0,0]
for k in C(off,3):
 K=frozenset(k)
 for w in C(off-K,3):
  W=frozenset(w);l,=off-W-K
  for x in (None,*K):
   X,Y=(W,K|{l}) if x is None else ((K-{x})|{l},W|{x})
   for i in rows-{R}:
    assert pay-{i,R}
    for p in pay-{i,R}:
     t,=rows-{i,R,p}
     for own,other in ((X,Y),(Y,X)):
      word({i:own,R:other,p:P,t:h},True);sizes[0]+=1
  for z in W:
   D=(W-{z})|{l}
   for g in K:
    H=(K-{g})|{z};V=D|{g};J=(K|W)-H
    for i in (B,T):
     for p in pay-{i,R}:
      t,=rows-{i,R,p}
      word({i:H,R:J,p:P,t:h});word({i:H,R:V,p:P,t:h},True);sizes[1]+=2
print('two-author no-Q divider / terminal maps',*sizes)
print('PASS: 9 new / 480 labelled; 34 cumulative / 1296 labelled; 85+279=364 distinct remaining in this frozen one-indispensable ledger.')
