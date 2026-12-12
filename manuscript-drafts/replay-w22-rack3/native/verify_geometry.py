"""Finite two-author old-source transport. Input is the true oriented retained-source ledger.
All real roles and the real spare are preserved in every matched card.
"""
import json,sys
from itertools import permutations,product
from collections import Counter
from pathlib import Path
from diamond_board import rack,E
orient=((25,6),(27,6),(7,25),(27,7),(11,21),(23,11),(15,23),(15,27),(15,29))
G=511
def g(m):return [i for i in range(9)if m>>i&1]
def rename(m,per):return sum(1<<per[j]for j in g(m))
marked=[q for q in permutations(range(4))if {rename(e,q)for e in E}==set(E)]
def pmask(s,p):return sum(1<<E.index(rename(e,p))for j,e in enumerate(E)if s>>j&1)
def match(w,d,old):
 for p in marked:
  ww,dd=pmask(w,p),pmask(d,p)
  for n in range(1,8):
   wm,mn,mx,R,U,V,f=rack(n)
   if wm!=ww or dd&mn!=mn or dd&~mx:continue
   target=(R,U,V,f)
   if any(rename(X&15,p)!=(Y&15)or(X&496).bit_count()!=(Y&496).bit_count()for X,Y in zip(old,target)):continue
   # Permuting ordinary isolates per disjoint parcel indeed gives a common bijection.
   for perm in permutations(range(4,9)):
    pi=tuple(p)+tuple(perm)
    if tuple(rename(X,pi)for X in old)==target:return n
 return None
def check(path):
 rows=json.loads(Path(path).read_text());table={(a,b):L for a,b,n,L in rows};stats=Counter();count=0;atts=set()
 for w,d in orient:
  selected=[(R,U,V,G^R^U^V)for R,U,V,typ in table[w,d]if typ=='w3'];cc=Counter()
  warm={e for j,e in enumerate(E)if w>>j&1}
  for R,U,V,z in selected:
   assert R.bit_count()==2 and z.bit_count()==1
   # W cannot keep old atom i instead of the free atom z forced dearer by the
   # same-third-atom paid/cold comparison. The replacement W room is a pair,
   # hence exposes only singleton heads each funded observer can afford.
   prune=any(any((z|(1<<j))in warm and ((1<<i)|(1<<j))not in warm for j in range(9)if 1<<j!=z and j!=i)for i in g(R))
   if prune:cc['W-swap']+=1;continue
   m=match(w,d,(R,U,V,z));assert m is not None,(w,d,R,U,V,z)
   cc[m]+=1;atts.add(m)
  print('PASS W,D',w,d,'raw',len(selected),'physical dispatch',dict(cc));stats.update(cc);count+=len(selected)
 assert count==34 and atts==set(range(1,8)) and sum(stats.values())==34
 print('PASS all nine retained books,',count,'role-and-spare slots,',dict(stats))
if __name__=='__main__':check(sys.argv[1])
