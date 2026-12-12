"""Fresh Worksheet 113, actual W centre payer, width 233 with real pure K triple."""
from pathlib import Path
from itertools import combinations as C,product,permutations
from functools import lru_cache
from collections import Counter
import json
D=Path(__file__).absolute().parent;H=512;I=511;F=508;reg=252
bits=lambda t:tuple(1<<g for g in range(10)if t>>g&1);masks=lambda t,k:[sum(g)for g in C(bits(t),k)]
pairs=tuple(masks(I,2));E=tuple(sorted([3]+[1|t for t in bits(F)]+[2|t for t in bits(reg)]));assert len(E)==14
def norm(t):
 a=iter(bits(reg))
 return tuple((v&~reg)|sum(next(a)for k in range((v&reg).bit_count()))for v in t)
@lru_cache(None)
def census():
 d=Counter()
 for a,b in [(1,2),(2,1)]:
  for xy in masks(F,2):
   X=xy|a
   for uv in masks(F^xy,2):
    J=b|uv;K=F^xy^uv
    for z in bits(X):d[(113,*norm((J,K,X^z,z)))]+=1
 return dict(d)
@lru_cache(None)
def sources():return sorted(census())
def offers(s):
 _,P,T,U,Z=s;X=U|Z;out=set();bags=[q&reg for q in (P,T,U,Z)]
 for y in E:
  if y&~X:continue
  t=(y&~reg)+sum(sum(bits(b)[:(b&y).bit_count()])for b in bags)
  for c in(1,2):out.add((c,t))
 return sorted(out)
def roots(s,cy):
 _,P,T,U,Z=s;X=U|Z;old=(U,P,T,H);r=set();cls=set();c,y=cy
 def add(i,a,b):
  if a!=b:r.add((i,a&~b,b&~a))
 def push(seq):cls.add(tuple(sorted(set(seq))))
 for i,v in enumerate(old):
  for g in bits(1023):add(i,g,0)
  for g in bits(I):add(i,H,g)
  for j,room in enumerate(old):
   if i!=j:
    for g in bits(room):add(i,v,room^g)
  for e in pairs:
   if e not in E:add(i,H,e)
 for g in bits(I):add(0,U,g)
 for e in pairs:
  if not e&~X:add(0,U,e);add(3,H,e)
  if not e&~P or not e&~T:add(0,H,e);add(3,H,e)
 for g in bits(U):add(0,g,Z)
 add(0,3,H);add(0,H,U);add(1,P,H);add(2,T,H)
 for e in E:
  if e!=3:push((i,e,H)for i in range(4))
 for i,k in C((1,2,3),2):push((j,e,H)for j in(i,k)for e in E)
 for a,b in C(E,2):
  if a&b:continue
  v,w=bits(a);x,z=bits(b)
  for e,f in ((v|x,w|z),(v|z,w|x)):
   for i in range(4):push([(i,H,a),(i,H,b)]+[(i,g,H)for g in(e,f)if g in E])
 heads=[e for e in E if not e&~X]
 push((i,b,old[i])for i in (1,2)for b in heads)
 for b in masks(F^T,3):
  for i in(1,3):add(i,H,b)
 # All pair heads of an exterior triple are cheap at each actual row; combining a proposed triple with two distinct real complement-spoke payers gives literal four funding.
 for b in masks(F,3):
  for a,d in C(E,2):
   if a&d or b&(a|d):continue
   for i,j,k in permutations(range(4),3):push(((i,H,b),(j,H,a),(k,H,d)))
 # A second disjoint funded exterior triple and real centre-payer are also a physical terminal.
 for a,b in C(masks(F,3),2):
  if a&b:continue
  for i,j,k in permutations(range(4),3):push(((i,H,a),(j,H,b),(k,H,3)))
 if c:
  assert(c,y) in offers(s);add(c,y,old[c]);add(c,y,H);add(0,U,old[c]);add(3,H,old[c])
  for b in masks(X,2):
   add(0,U,b);add(3,H,b);add(c,y,b)
   if c==1:add(2,T,b)
  for g in bits(y):add(c,g,X^y)
 # Same-source W prices can be ordered only in indistinguishable marked common-good cells.
 for a,b in C(bits(reg),2):
  if all(bool(a&v)==bool(b&v)for v in (P,T,U,Z,y)):add(0,a,b)
 cc=set()
 for f in cls:
  q=set(f)
  if q&r:continue
  cc.add(tuple(sorted(x for x in q if(x[0],x[2],x[1])not in r)))
 return sorted(r),[list(cl)for cl in sorted(cc)]
@lru_cache(None)
def strengthened(s,cy):
 from stock import make
 from strong_banks import deduct
 from pareto import refine
 r,cl=roots(s,cy);rr,cl=refine(s,r,cl);rr=set(rr);rr|=make(E,sorted(rr),cl);rr|=deduct(E,s,cy,sorted(rr));rr|=make(E,sorted(rr),cl)
 cc=set()
 for f in cl:
  q=set(f)
  if q&rr:continue
  cc.add(tuple(sorted(x for x in q if(x[0],x[2],x[1])not in rr)))
 return sorted(rr),[list(cl)for cl in sorted(cc)]
