"""Finite peer-Pareto refinement inside W's own attained one-free class. See PAW-PEER-RECOURSE.md."""
from itertools import product
from functools import lru_cache
def refine(s,r,cls,audit=None):
 _,p,t,u,z=s; base=(u,p,t,512);ro=[set()for i in range(4)]
 for i,a,b in r:
  if a!=b:ro[i].add((a&~b,b&~a))
 for i in range(4):
  for g in range(9):
   a,b=base[i],1<<g
   if a!=b:ro[i].add((a&~b,b&~a))
 def known(i,a,b):
  a,b=a&~b,b&~a
  if not b:return True
  return (a,b)in ro[i] or any(xx&~a==0 and b&~yy==0 for xx,yy in ro[i])
 # This is only preference closure under cancellation and free disposal, not inferred cardinality.
 @lru_cache(None)
 def comp(i,a,b):return 1 if known(i,a,b)else -1 if known(i,b,a)else 0
 out=[];units=set();clause_seen=set();all9=511;other=all9^u
 for g in range(9):
  if not(other>>g&1):continue
  pool=other^(1<<g);a=pool
  while a:
   b=pool^a
   if a.bit_count()>=2 and b.bit_count()>=2 and (a,b)!=(p,t):
    new=(u,a,b,512);need=[(1,a,p),(2,b,t)]
    for i,x in enumerate(new):
     for k,y in enumerate(new):
      if i!=k:need.extend((i,x,y^(1<<j))for j in range(10)if y>>j&1 and comp(i,base[i],y^(1<<j))!=1)
    if not any(comp(i,x,y)<0 for i,x,y in need):
     cut=sorted(set((i,y&~x,x&~y)for i,x,y in need if comp(i,x,y)==0))
     if len(cut)<=7 and tuple(cut)not in clause_seen:
      if any((i,b,a)in cut for i,a,b in cut):a=(a-1)&pool;continue
      clause_seen.add(tuple(cut))
      if audit:audit(s,r,cut,tuple(new),0)
      if len(cut)==1:units.add(cut[0])
      else:out.append(cut)
   a=(a-1)&pool
 return sorted(set(r)|units),list(cls)+out
