from itertools import combinations as C
from functools import lru_cache
H=512
def refine(s,rr,cs,level=1):
 _,p,t,u,z=s;w=(u,p,t,H);rows=[set()for _ in range(4)]
 norm=lambda a,b:(a&~b,b&~a)
 for i,a,b in rr:rows[i].add(norm(a,b))
 for i,x in enumerate(w):
  for g in range(9):rows[i].add(norm(x,1<<g))
 @lru_cache(None)
 def known(i,a,b):
  a,b=norm(a,b)
  return not b or (a,b)in rows[i] or any(xx&~a==0 and b&~yy==0 for xx,yy in rows[i])
 @lru_cache(None)
 def test(i,a,b):
  return 1 if known(i,a,b)else -1 if known(i,b,a)else 0
 def heads(q):return [q^1<<k for k in range(10)if q>>k&1]
 clauses=set();units=set()
 for zz in range(9):
  Z=1<<zz
  if Z&u:continue
  bank=511^(u|Z);a=bank
  while a:
   b=bank^a
   if a.bit_count()==p.bit_count()and b.bit_count()==t.bit_count() and (a,b)!=(p,t):
    new=(u,a,b,H)
    # Genuine Pareto test only: neither continuing owner loses; at least one changed room strictly improves.
    need=[(1,a,p),(2,b,t)]
    # A new one-free source with same eta and role sizes must actually fund both assigned continuing owners and satisfy all literal EFX.
    need.extend([(1,a,H),(2,b,H)])
    for i,x in enumerate(new):
     for k,y in enumerate(new):
      if i!=k:need.extend((i,x,head)for head in heads(y))
    if not any(test(*n)==-1 for n in need):
     cut=tuple(sorted({(i,y&~x,x&~y)for i,x,y in need if test(i,x,y)==0}))
     if len(cut)<=12 and not any((i,b,a)in cut for i,a,b in cut):
      if len(cut)==1:units.add(cut[0])
      else:clauses.add(cut)
   a=(a-1)&bank
 return sorted(set(rr)|units),cs+[list(k)for k in sorted(clauses)]
