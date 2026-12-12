from pathlib import Path
top=Path(__file__).resolve().parent.parent
import runpy,contextlib,io,itertools as I
from functools import lru_cache
with contextlib.redirect_stdout(io.StringIO()):s=runpy.run_path(str(top/"entrances"/"check.py"))
E=s['E'];K=s['sol']['residual1'];masks=s['ms'];RR=set(range(4));comp={0:5,1:4,2:3,3:2,4:1}
def edge(u,v):return E.index(tuple(sorted((u,v))))
@lru_cache(None)
def rank(m):
 return tuple(r for r in I.permutations(range(4)) if all(not (m>>edge(x,w)&1 and not (m>>edge(y,w)&1)) or r[x]>r[y] for x,y,w in I.permutations(range(4),3)))
@lru_cache(None)
def stocked(M,f,p,i,j):
 O=RR-{i,j}
 if any(M[k]>>p&1 for k in O):return True
 # iff two non-F rows wished disjoint off-P tripods, they hold one opposite anchor each
 assert f in O
 ext=tuple(RR-set(E[p]))
 for x,y in I.permutations(ext,2):
  for ri,rj in I.product(rank(M[i]),rank(M[j])):
   if not any(ri[u]>=ri[x] and rj[v]>=rj[y] and any(M[o]>>edge(*tuple(RR-{u,v}))&1 for o in O) for u,v in I.permutations(RR,2)):return False
 return True
def good(M,f,source=False):
 others=RR-{f};H=[]
 for p in range(5):
  book={i for i in others if M[i]>>p&1}
  if not book:continue
  q=comp[p]
  if not (M[f]>>p&1): # width 2 when P is F-cold minimal paid veto
   if any(M[j]>>q&1 for j in others):return False
   if not all(stocked(M,f,p,i,j) for i,j in I.combinations(others,2)):return False
  if q!=5 and not (M[f]>>q&1):return False  # width 3 opposite funded and must be F-paid
  for b in book:
   for r in others-{b}:
    if not stocked(M,f,p,b,r):return False
 return True
L=[]
for M in K:
 for f in RR:
  O=M[:f]+M[f+1:]
  if s['status'](O+(0,))==-1 and good(M,f):
   L.append((M,f,len({p for a in s['action'] for p in I.permutations(a[x] for x in M)})))
from collections import Counter
import json
old25=runpy.run_path(str(top/"majority-live-reserve"/"check.py")) if False else None
with contextlib.redirect_stdout(io.StringIO()):
 old=runpy.run_path(str(top/"two-author-cross"/"check.py"))
assert old['old']|{b for b,_,_ in old['L']}<={b for b,_,_ in L}
S={M for M,_,_ in L};assert len(S)==306 and sum(n for _,_,n in L)==19968
a=Counter(sum(map(bool,M)) for M in S)
remaining=sorted(set(K)-S);assert a=={3:51,4:255} and len(remaining)==92
print('one-indispensable covered',len(S),'fixed-core labelled',sum(n for _,_,n in L),'active split',sorted(a.items()))
print('previous 49 included, additional',len(S)-49,'remaining',len(remaining))
print('three/four active residual split',sorted(Counter(sum(map(bool,M)) for M in remaining).items()))
if '--keys' in __import__('sys').argv:print(json.dumps({'covered':sorted(S),'remaining':remaining},separators=(',',':')))
print('PASS: marked-price stock exchange; no zero-indispensable, unmatched or whole-five credit.')
