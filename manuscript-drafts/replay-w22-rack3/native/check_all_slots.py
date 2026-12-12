"""One physical marked-and-owner-preserving chart for every retained width-3/4 slot, all 21 books.
No price solver, unpermitted D-sign or missing height is accepted.
"""
import json,sys
from itertools import permutations
from collections import Counter
import verify_geometry as V
from diamond_board import E,h,a,b,c,d,u,v,k,l,z,P,Q
def possible(w,i,j):
 paid={e for n,e in enumerate(E)if w>>n&1}
 return any((i|(1<<t))in paid and (j|(1<<t))not in paid for t in range(9)if 1<<t not in(i,j))
def common_pi(mark,old,target):
 for pp in permutations(range(4,9)):
  p=tuple(mark)+pp
  if tuple(V.rename(x,p)for x in old)==target:return True
 return False
def width4(w,dm,old):
 R,bank,T,f=old;S=R|f
 assert S.bit_count()==4 and T.bit_count()==3 and bank in E and dm>>E.index(bank)&1
 shared=w>>E.index(bank)&1
 if bank==a|b:
  assert shared;return 'flexible central P'
 opposite=15^bank;assert opposite in E
 wq=w>>E.index(opposite)&1
 if not wq:assert shared and dm>>E.index(opposite)&1 and w.bit_count()==4
 if not (T&15):
  assert shared and not wq;return 'K pure-funding contradiction'
 if not S&15:
  assert shared and not wq;return 'all genuine S-vetoes excluded'
 assert (S&15).bit_count()==1 and (T&15).bit_count()==1
 if f&15:
  assert (R&15)==0 and any(possible(w,f,1<<g)for g in V.g(R))
  return 'W marked-spare improvement'
 for pi in V.marked:
  if V.rename(bank,pi)!=P:continue
  wm,am=V.pmask(w,pi),V.pmask(dm,pi)
  if shared and wq:
   assert wm&18==18 and am&2;pack='shared/opposite'
  elif shared:
   assert wm==15 and am&18==18;pack='shared/no-opposite'
  else:
   if not wq or wm not in(29,21,25):continue
   assert am&2;pack='unshared '+str(wm)
  for n,m in[(1,b),(3,d)]:
   if common_pi(pi,old,(m|u|v,P,(Q^m)|k|l,z)):return f'{pack} p={n}'
 raise Exception(('missing width-four physical chart',w,dm,old))
def check(path):
 rows=json.loads(open(path).read());table={(a,b):L for a,b,n,L in rows}
 nine={tuple(sorted(q)):q for q in V.orient}
 eleven={(2,29),(2,31),(3,29),(3,31),(6,31),(7,31),(10,23),(10,31),(11,31),(15,31),(31,31)}
 twelve=eleven|{(10,21)};tot=Counter();tot3=Counter()
 for book in sorted({tuple(sorted(x))for x in table}):
  if book in nine:w,d0=nine[book]
  else:w,d0=book[::-1]
  assert w.bit_count()>=d0.bit_count()
  r3=Counter();r4=Counter()
  for R,B,K,slot in table[w,d0]:
   old=(R,B,K,511^R^B^K);ff=old[-1]
   if slot!='w3':r4[width4(w,d0,old)]+=1;continue
   assert book in nine and R.bit_count()==2 and ff.bit_count()==1
   if any(possible(w,ff,1<<g)for g in V.g(R)):r3['W swap']+=1
   else:
    n=V.match(w,d0,old);assert n;r3['width-3 rack '+str(n)]+=1
  assert bool(r3)==(book not in twelve)
  tot.update(r4);tot3.update(r3);print('PASS',book,'nominee',w,'width-four',dict(r4),'width-three',dict(r3))
 assert len(twelve)==12 and len(nine)==9 and sum(tot3.values())==34
 print('PASS 21/21 matched two-author diamond;',sum(tot.values()),'oriented width-four slots',dict(tot),';',sum(tot3.values()),'oriented width-three slots',dict(tot3))
if __name__=='__main__':check(sys.argv[1])
