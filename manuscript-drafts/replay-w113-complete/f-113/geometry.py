"""Fresh seven/six W113 width four inlet. Enumerate labelled originals, explicitly transport offers and reconstruct original signed price guards independently of the proposer."""
from itertools import product,combinations as cb,permutations
from functools import lru_cache
from collections import Counter
H=512;I=511;F=508
def bits(v):return tuple(1<<j for j in range(10)if v&(1<<j))
def take(v,n):return [sum(s)for s in cb(bits(v),n)]
B=take(I,2);triples=take(F,3);E=tuple([3]+[1|v for v in bits(508)]+[2|v for v in bits(252)])
@lru_cache(None)
def gm():
 maps=[]
 for com in permutations(range(2,8)):
  for priv in [(8,)]:
   f=(0,1)+com+priv;maps.append([sum(1<<f[k]for k in range(9)if y>>k&1)for y in range(512)])
 return maps
@lru_cache(None)
def sources():
 found=Counter()
 # Independently enumerate old actual labelled roles; canonical images may swap equal-width continuers with their actual prices.
 for z in bits(I):
  for nw in(4,):
   for u in take(I^z,nw):
    x=u|z
    if 3&x==3 or nw==2 and all(e&x!=e for e in E):continue
    for np in range(2,5):
     nt=8-nw-np
     if np>nt or nt>4:continue
     for p in take(I^x,np):
      t=I^(x|p)
      if np==2 and p not in E or nt==2 and t not in E or np>2 and p&3==3 or nt>2 and t&3==3:continue
      # The producer's canonical physical representative assigns the smallest common and private labels first to P, then T, then U, then Z. Its tuple-minimum over swapping P/T is then genuine.
      vals=[]
      for a,b in ([(p,t),(t,p)]if np==nt else[(p,t)]):
       best=min((m[a],m[b],m[u],m[z])for m in gm());vals.append(best)
      found[(1134,*min(vals))]+=1
 S=sorted(found,key=lambda s:(s[3].bit_count(),s));assert all(found[s]>0 for s in S);return S,found
def offers(s):
 _,p,t,u,z=s;x=u|z
 return {(i,y)for i,bank in((1,p),(2,t)) if bank!=3 for n in range(2,x.bit_count())for y in take(x,n)if n>2 or y in E}
def eq(s,y,b):
 return any(m[y]==b and all(m[q]==q for q in s[1:])for m in gm())
def signed(s,cy):
 _,p,t,u,z=s;x=u|z;c,y=cy;old=(u,p,t,H);ds=set();cl=[]
 def grow(i,a,b):
  if a!=b:ds.add((i,a&~b,b&~a))
 def known(i,e):return i==0 and e==3 or i in(1,2)and old[i]==e or c==i and y==e
 for i in range(4):
  for a in bits(1023):grow(i,a,0)
  for a in bits(I):grow(i,H,a)
  for e in B:
   if e not in E or(i in(0,3)and not e&~x):grow(i,H,e)
  for j,ow in enumerate(old):
   if j!=i:
    for a in bits(ow):grow(i,old[i],ow^a)
 for a in bits(I):grow(0,u,a)
 grow(0,H,u);grow(1,p,H);grow(2,t,H);grow(0,3,H)
 for q in B+triples:
  if q&x==q:grow(0,u,q);grow(3,H,q)
 assert cy==(0,0) and u.bit_count()==4 and p.bit_count()==t.bit_count()==2 and p!=3 and t!=3 and x&3==0
 for j,b in ((1,p),(2,t)):
  for a in bits(b):
   for i,held in enumerate(old):
    if i!=j:
     grow(i,held,a)
     if i in(0,3):grow(i,H,a)
   grow(j,a,z)
 cl.append([(i,x^a,old[i])for i in(1,2)for a in bits(x)])
 for cat in (252,):
  for a,b in cb(bits(cat),2):
   if all(bool(a&q)==bool(b&q)for q in (p,t,u,z,y)):grow(0,a,b)
 for e in sorted(set(E)-{3}):cl.append([(k,e,H)for k in range(4)])
 for j,k in cb((1,2,3),2):cl.append([(i,e,H)for i in(j,k)for e in E])
 # 01 at W has no preferred orientation.
 cl.append([(k,b,H)for k in range(4)for b in triples])
 for v in triples:
  # Contrapose the conditional real paid matching at each genuine candidate funder of v. Three original named distinct prospective owners.
  for e,f in cb(E,2):
   if e&f or v&(e|f):continue
   for i in range(4):
    for j,k in permutations([a for a in range(4)if a!=i],2):
     guard=[(i,H,v),(j,H,e),(k,H,f)];cl.append([g for g in guard if not known(g[0],g[2])])
 for i in range(4):
  for e in E:
   if known(i,e):
    for a in bits(e):
     for b in bits(I^e):
      if a|b not in E:grow(i,e^a,b)
 for e,f in cb(E,2):
  if e&f:continue
  a,b=bits(e);d,g=bits(f)
  for k,l in((a|d,b|g),(a|g,b|d)):
   for i in range(4):cl.append([(i,H,q)for q in (e,f)if not known(i,q)]+[(i,q,H)for q in(k,l)if q in E])
 from stock import make
 from strong_banks import deduct
 from extra_matching import independent
 from pareto import refine
 ds.update(make(E,sorted(ds),cl));ds.update(deduct(E,s,cy,sorted(ds)));ds.update(make(E,sorted(ds),cl))
 cl.extend(independent(s,ds,E));return refine(s,sorted(ds),cl)
