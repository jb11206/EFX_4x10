"""Replay both scopes plus complete reserve-roster and no-opposite checks."""
from pathlib import Path
from itertools import combinations as C, permutations
from contextlib import redirect_stdout
from collections import Counter
import runpy, io
top=Path(__file__).resolve().parent.parent
with redirect_stdout(io.StringIO()):
 s=runpy.run_path(str(top/'entrances'/'check.py'))
 phys=runpy.run_path(str(top/'three-author-one-opposite'/'physical_check.py'))
checkword=phys['word'];one=phys['one'];off=phys['off'];P=phys['P'];h=phys['Hh'];rows=set(range(4));F,B,R,T=range(4)
res=s['sol']['residual1'];counts=Counter();L=[]
for M in res:
 for i in rows:
  O=M[:i]+M[i+1:]
  if s['status'](O+(0,))!=-1:continue # F indispensable
  assert any(q>0 for q in O) and s['status'](M)==1
  if not all(sum(m>>e&1 for m in M)>=3 for e in range(5) if any(m>>e&1 for m in O)):continue
  # Each chosen non-F paid pair has empty or singleton funded disjoint-pair
  # family; every possible disjoint pair is paid only by the chosen F.
  for e in range(5):
   if not any(m>>e&1 for m in O):continue
   p=set(s['E'][e]); J={j for j in range(5) if p.isdisjoint(s['E'][j])}
   assert len(J)<=1 and all(not any(m>>j&1 for m in O) for j in J)
  n=len({p for a in s['action'] for p in permutations(a[m] for m in M)})
  L.append((M,i,n));counts['canonical',sum(bool(m) for m in M)]+=1;counts['labelled',sum(bool(m) for m in M)]+=n
assert len(set(M for M,_,_ in L))==len(L)==25 and counts=={('canonical',4):25,('labelled',4):816}
print('source',len(res),'conservative keys; excluded actual majority family:')
for M,i,n in L:print(' ',M,'F-row',i,'labelled',n)
print('remaining after just this theorem:',len(res)-len(L))
# Source can choose P anew; generate all rosters with 3 or 4 true holders.
Cts=Counter()
for n in (3,4):
 for pp in C(rows,n):
  actual=set(pp);nonF=actual-{F}
  for i in rows-{F}:
   assert nonF-{i};Cts['Q stocks actual P authors']+=len(nonF-{i})
  for i in rows:
   for j in rows-{i}:
    assert actual-{i,j};Cts['tripod stocks actual P authors']+=len(actual-{i,j})
  # No Q: test widths, splitter closures and all physical terminal maps.
  for ss in C(off,3):
   K=frozenset(ss)
   for ww in C(off-K,3):
    W=frozenset(ww);l,=off-W-K
    # In width two the old ordinary pair need not be paid by B; P is the chosen veto.
    for p in actual-{B,R}:
     t,=rows-{B,R,p};checkword({B:K,R:W,p:P,t:h});Cts['no-Q width-two maps']+=1
    if B not in actual:continue # P is B's own old paid pair only in width three
    for g in (None,*K):
     X,Y=(W,K|{l}) if g is None else ((K-{g})|{l},W|{g})
     assert len(X)==3 and len(Y)==4 and X.isdisjoint(Y) and X|Y==off
     for i in rows-{R}:
      for p in actual-{i,R}:
       t,=rows-{i,R,p}
       for own,other in ((X,Y),(Y,X)):
        checkword({i:own,R:other,p:P,t:h},True);Cts['no-Q full divider maps']+=1
    for z in W:
     D=(W-{z})|{l}
     for g in K:
      H=(K-{g})|{z};V=D|{g};J=(K|W)-H
      assert H|V==off and H.isdisjoint(V) and len(J)==3 and J.isdisjoint(H)
      for i in (B,T):
       for p in actual-{i,R}:
        t,=rows-{i,R,p}
        checkword({R:J,i:H,p:P,t:h});checkword({R:V,i:H,p:P,t:h},True)
        Cts['no-Q terminal maps']+=2
for k in sorted(Cts):print(k,Cts[k])
print('PASS: 25 canonical (816 fixed-core labelled), including the singleton predecessor; one- and no-opposite cases, every actual sponsor roster.')
