"""Original 14-edge width-two cold-triple/actual opposite-spoke W. No stored source or price signs."""
from pathlib import Path
from itertools import permutations,combinations as C
from functools import lru_cache
D=Path(__file__).absolute().parent;H=512;I=511;F=508;M=252;tag=1132
bits=lambda n:tuple(1<<g for g in range(10)if n>>g&1)
def masks(n,k):return [sum(t)for t in C(bits(n),k)]
E=[3]+[1+x for x in bits(F)]+[2+x for x in bits(M)];pairs=masks(I,2);tri=masks(F,3)
def norm(r):
 it=iter(bits(M));return tuple((v&~M)+sum(next(it)for _ in bits(v&M))for v in r)
def raw():
 for r,s in ((1,2),(2,1)):
  for l,a,f in permutations(bits(F),3):
   P=s|a;T=F^(l|a|f);U=r|l
   if P in E:yield P,T,U,f
@lru_cache(None)
def sources():return sorted({(tag,*norm(s))for s in raw()})
def offers(s):
 _,P,T,U,f=s;X=U|f;out=set()
 for y in masks(X,2):
  if y in E:out.update((i,y)for i in(1,2))
 return sorted(out)
def roots(s,cy):
 _,P,T,U,f=s;X=U|f;old=(U,P,T,H);rr=set();cs=set();c,y=cy
 def add(i,a,b):
  if a!=b:rr.add((i,a&~b,b&~a))
 def push(z):cs.add(tuple(sorted(set(z))))
 for i,b in enumerate(old):
  for g in bits(1023):add(i,g,0)
  for g in bits(I):add(i,H,g)
  for e in pairs:
   if e not in E:add(i,H,e)
  for t in tri:add(i,H,t)
  for j,o in enumerate(old):
   if i!=j:
    for g in bits(o):add(i,b,o^g)
 for g in bits(I):add(0,U,g)
 add(1,P,H);add(2,T,H);add(0,H,U);add(0,3,H)
 for e in E:push((i,e,H)for i in range(4))
 for i,j in C((1,2,3),2):push((k,e,H)for k in(i,j)for e in E)
 # This SAME W pays some pair of genuinely disjoint opposite spokes. Equivalent clauses: each side represented and no single exterior vertex hits them all.
 for v in (1,2):push((0,e,H)for e in E if e&3==v)
 for a in bits(F):push((0,e,H)for e in E if e!=3 and not e&a)
 for a,b in C(E,2):
  if not a&b:
   i=a&3;j=b&3
   for k in range(4):
    push([(k,H,a),(k,H,b),(k,3,H)])
    push([(k,H,a),(k,H,b),(k,i|(b&F),H),(k,j|(a&F),H)])
 for v in masks(X,2):
  add(0,U,v);add(3,H,v)
 for g in bits(U):add(0,g,f)
 for g in bits(P):add(1,g,f)
 # Every regular leaf in a given old room can be named in W-value order. Retain the same marked-offer membership.
 for a,b in C(bits(M),2):
  if any(w&a and w&b for w in old) and bool(a&y)==bool(b&y):add(0,a,b)
 # Failed append: the least wanted proper packet must be a pair, and can be wanted only by a real continuer.
 push((j,e,old[j])for j in(1,2)for e in masks(X,2)if e in E)
 if c:
  assert (c,y)in offers(s)
  add(c,y,old[c]);add(c,y,H);add(0,U,old[c]);add(3,H,old[c])
  for v in masks(X,2):
   add(c,y,v)
   if c==1:add(2,T,v)
  for g in bits(y):
   for t in bits(X^y):add(c,g,t)
 out=set()
 for z in cs:
  if not(z and rr.intersection(z)):out.add(tuple(t for t in z if(t[0],t[2],t[1])not in rr))
 return sorted(rr),[list(z)for z in sorted(out)]
def strengthened(s,cy):
 from stock import make
 from strong_banks import deduct
 from extra_matching import more
 from lexbank import refine
 r,cl=roots(s,cy);r=sorted(set(r)|make(E,r,cl));r=sorted(set(r)|deduct(E,s,cy,r));r=sorted(set(r)|make(E,r,cl));cl+=more(s,r,E);r,cl=refine(s,r,cl);r=sorted(set(r)|make(E,r,cl))
 return r,cl
