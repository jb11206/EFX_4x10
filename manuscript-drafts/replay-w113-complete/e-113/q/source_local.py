"""Genuine W113 three/two/three actual source of arbitrary true centre payer. Unique physical support and hot-triple guards, no nomination preference or funding at W presumed."""
from pathlib import Path
from itertools import product,permutations,combinations as C
from math import factorial
from collections import Counter
from functools import lru_cache
import sys
D=Path(__file__).absolute().parent;sys.path.insert(0,str(D))
from pareto import refine
from stock import make
from strong_banks import deduct
def at(x):return [1<<k for k in range(10)if x>>k&1]
H=512;E=[3,257]+[a|b for a in (1,2)for b in at(252)]
EX=at(508);QT=[sum(v)for v in C(EX,3)];assert len(E)==14 and len(QT)==35
@lru_cache(None)
def census():
 r=Counter()
 for fix in product(range(4),repeat=3):
  b=[sum(g for g,k in zip((1,2,256),fix)if k==row)for row in range(4)]
  counts=[n-v.bit_count()for n,v in zip((2,3,3,1),b)]
  if min(counts)<0:continue
  ptr=2;rm=[]
  for a,k in zip(b,counts):rm.append(a|sum(1<<l for l in range(ptr,ptr+k)));ptr+=k
  p,t,u,z=rm
  if p not in E or t&3==3 or (u|z)&3==3:continue
  n=factorial(6)
  for k in counts:n//=factorial(k)
  r[(113323,*rm)]+=n
 return r
@lru_cache(None)
def sources():return sorted(census())
def offers(s):
 _,p,t,u,z=s;x=u|z;out=[]
 for c,b in [(1,p),(2,t)]:
  if b==3:continue
  for v in range(1,512):
   if v&~x or not 2<=v.bit_count()<x.bit_count()or v.bit_count()==2 and v not in E:continue
   if any(bool(v&a)<bool(v&b) for m in(p,t,u,z) for a,b in C(at(m&252),2)):continue
   out.append((c,v))
 return out
@lru_cache(None)
def strengthened(s,cy):
 _,p,t,u,z=s;c,y=cy;x=u|z;w=(u,p,t,H);r=set();cl=set()
 def sign(i,a,b):
  if a!=b:r.add((i,a&~b,b&~a))
 def push(T):cl.add(tuple(sorted(set(T))))
 for i,v in enumerate(w):
  for b in at(1023):sign(i,b,0)
  for b in at(511):sign(i,H,b);sign(0,u,b)
  for a,b in C(at(511),2):
   if a|b not in E:sign(i,H,a|b)
  for j,opp in enumerate(w):
   if i!=j:
    for g in at(opp):sign(i,v,opp^g)
 for i,a,b in [(0,3,H),(0,1,256),(0,H,u),(1,p,H),(2,t,H)]:sign(i,a,b)
 for i in(1,2):
  if w[i].bit_count()==2:
   for g in at(w[i]):sign(i,g,z)
  else:
   for a,b in C(at(w[i]),2):sign(0,H,a|b);sign(3,H,a|b)
 for q in range(1,512):
  if q&~x==0 and(q.bit_count()<=2 or q.bit_count()==3 and not any(e&~q==0 for e in E)):sign(0,u,q);sign(3,H,q)
 for i in (1,2):
  if w[i]==3:sign(3-i,x,w[3-i]);sign(0,u,w[3-i]);sign(3,H,w[3-i])
 # If W or bare L cofunds the actually held pair P, its opposite bank is bounded as in the count-free exact-bank recut.
 for i in(0,3):
  for j,a,b in((0,u,t),(1,H,t),(3,H,t),(2,x,t)):push([(i,H,p),(j,a,b)])
 for m in (p,t,u,z):
  for a,b in C(at(m&252),2):
   if bool(y&a)==bool(y&b):sign(0,a,b)
 push((i,q,w[i])for i in(1,2)for g in at(x)for q in [x^g]if q.bit_count()!=2 or q in E)
 for e in E:
  if e!=3:push((i,e,H)for i in range(4))
 for i,k in C((1,2,3),2):push((j,e,H)for j in(i,k)for e in E)
 for a,b in C(E,2):
  if a&b:continue
  for i in range(4):push([(i,H,a),(i,H,b),(i,3,H)])
 if c:
  assert cy in offers(s);sign(c,y,w[c]);sign(0,u,w[c]);sign(3,H,w[c])
  for v in range(1,512):
   if v&~x:continue
   if v.bit_count()<y.bit_count():
    for i in range(4):sign(i,w[i],v)
   if v.bit_count()==y.bit_count():
    sign(0,u,v);sign(3,H,v);sign(c,y,v)
    for i in (1,2):
     if w[i]==3 or c==1 and i==2:sign(i,w[i],v)
  for a in at(y):
   for b in at(x^y):sign(c,a,b)
 r,cc=refine(s,sorted(r),sorted(cl));r=set(r)
 for _ in range(2):r|=make(E,sorted(r),cc);r|=deduct(E,s,cy,sorted(r))
 cl=set(tuple(v)for v in cc);push((i,q,H)for i in range(4)for q in QT)
 for i in range(4):
  for sub in C(E,11):push((i,H,e)for e in sub)
  for q in QT:
   # A pair of disjoint funded exterior tripods on distinct rows forces any third row's centre payment to fail.
   for oth in QT:
    if oth<q or q&oth:continue
    for j in set(range(4))-{i}:
     for k in set(range(4))-{i,j}:push([(i,H,q),(j,H,oth),(k,H,3)])
   for a,b in C(E,2):
    if a&b or q&(a|b):continue
    for j,k in permutations([h for h in range(4)if h!=i],2):push([(i,H,q),(j,H,a),(k,H,b)])
 cc=set()
 for f in cl:
  y0={(i,a&~b,b&~a)for i,a,b in f if a!=b}
  if not y0&r:cc.add(tuple(sorted(t for t in y0 if(t[0],t[2],t[1])not in r)))
 return sorted(r),[list(f)for f in sorted(cc)]
