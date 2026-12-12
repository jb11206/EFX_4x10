"""Independent W113 (4,2,2) true crossing-payer cold sector. Physical census and integer premises for the three UNSPLIT sources only; no proposal, floating prices or imported chart body."""
from itertools import combinations as choose,product,permutations
from collections import Counter
from pathlib import Path
import sys
Q=Path(__file__).absolute().parent/'q';sys.path.insert(0,str(Q))
from stock import make
from strong_banks import deduct
from pareto import refine
H=512;O=511;R=252;L=508
def bits(v):return [2**g for g in range(10)if v&(2**g)]
def sz(v,n):return [sum(a)for a in choose(bits(v),n)]
E={3}|{a+1 for a in bits(L)}|{a+2 for a in bits(R)}
assert len(E)==14
def genuine_placement(p,t,u,z):
 if p.bit_count()!=2 or t.bit_count()!=2 or u.bit_count()!=4 or z.bit_count()!=1:return False
 if p not in E or t not in E or p&3!=1 or t&3!=2:return False
 return True
def census():
 counter=Counter();rep={}
 for a in product(range(4),repeat=9):
  if [a.count(i)for i in range(4)]!=[2,2,4,1]:continue
  p,t,u,z=row=tuple(sum(1<<g for g in range(9)if a[g]==i)for i in range(4))
  if not genuine_placement(*row):continue
  k=1 if p&256 else 2 if u&256 else 3
  counter[k]+=1;rep[k]=min(rep.get(k,row),row)
 assert counter=={1:30,2:120,3:30}
 return [(k,*rep[k])for k in sorted(rep)],counter
def kernel(s):
 k,p,t,u,z=s;w=[u,p,t,H];X=u|z;rr=set();cq=set()
 def gt(i,b,a):
  if a!=b:rr.add((i,b&~a,a&~b))
 def clause(a):cq.add(tuple(sorted(set(a))))
 for i in range(4):
  for g in bits(1023):gt(i,g,0)
  for g in bits(O):gt(i,H,g)
  for e in set(sz(O,2))-E:gt(i,H,e)
  for a in sz(L,3):gt(i,H,a)
  for j,ow in enumerate(w):
   if i!=j:
    for g in bits(ow):gt(i,w[i],ow^g)
 for g in bits(O):gt(0,u,g)
 for i,a,b in ((1,p,H),(2,t,H),(0,H,u),(0,3,H)):gt(i,a,b)
 for i,bank in enumerate((p,t),1):
  for g in bits(bank):gt(i,g,z)
 for n in range(1,5):
  for a in sz(X,n):gt(0,u,a);gt(3,H,a)
 for g in bits(u):gt(0,g,z)
 for a,b in choose(bits(R),2):
  if all(bool(a&v)==bool(b&v)for v in w+[z]):gt(0,a,b)
 clause((i,X^g,w[i])for i in [1,2]for g in bits(X))
 for e in sorted(E-{3}):clause((i,e,H)for i in range(4))
 for i,j in choose((1,2,3),2):clause((v,e,H)for v in(i,j)for e in E)
 for b in (1,2):clause((0,e,H)for e in E if e&3==b)
 for a in bits(L):clause((0,e,H)for e in E if e!=3 and e&a==0)
 # All hypotheses bound point by point to actual payers. For each quadruple, A:funded quartet and two perpendicular disjoint funded pairs + h is a literal contradiction at distinct owners.
 for i in range(4):
  for j,l in permutations([a for a in range(4)if a!=i],2):
   for ee,ff in choose(sorted(E),2):
    if ee&ff:continue
    for v in sz(L&~(ee|ff),4):clause([(i,H,v),(j,H,ee),(l,H,ff)])
 for ar in choose(range(4),3):clause((i,T,H)for i in ar for T in sz(L,4))
 for a,b in choose(sorted(E),2):
  if a&b:continue
  g,h=bits(a);j,k=bits(b)
  for c,d in ((g+j,h+k),(g+k,h+j)):
   for i in range(4):clause([(i,H,a),(i,H,b)]+[(i,e,H)for e in(c,d)if e in E])
 cls=[list(c)for c in sorted(cq)];rr.update(make(sorted(E),sorted(rr),cls));rr.update(deduct(sorted(E),s,(0,0),sorted(rr)));rr.update(make(sorted(E),sorted(rr),cls))
 row,cs=refine(s,sorted(rr),cls);r=set(row);keep=set()
 for seq in cs:
  c={(i,a&~b,b&~a) for i,a,b in seq if a!=b}
  if r.isdisjoint(c):keep.add(tuple(sorted(v for v in c if(v[0],v[2],v[1])not in r)))
 return sorted(r),[list(c)for c in sorted(keep)]
