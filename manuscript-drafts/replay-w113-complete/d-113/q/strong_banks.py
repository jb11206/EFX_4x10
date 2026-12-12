"""One-way price bounds at an actual old source. Every bank and every literal foreign head is checked. No inference assumes that a mere payer of an edge exceeds its old room."""
from itertools import combinations
def deduct(E,src,cy,terms):
 _,P,T,U,Z=src;c,Y=cy;H=512;held=(U,P,T,H);r=[set()for _ in range(4)]
 for i,a,b in terms:r[i].add((a&~b,b&~a))
 def known(i,a,b):return not b&~a or (a&~b,b&~a)in r[i]
 ordinary=range(512);hd=[tuple(q^(1<<j)for j in range(9)if q>>j&1)for q in ordinary]
 cold=[{q for q in ordinary if known(i,H,q)}for i in range(4)]
 old=[{q for q in ordinary if known(i,held[i],q)}for i in range(4)]
 wallets=[(1,P),(2,T)]+([(c,Y)]if Y else[])+[(i,e)for i in range(4)for e in E if known(i,e,H)]
 # Exact funds (J,P),(K,T),(claimant,Y) follow from their original appointment even if an intermediate translation is omitted from the primitive representation.
 def dominates_old(i,w):return w==held[i] or (c,Y)==(i,w) or (i==0 or i==3)or known(i,w,held[i])
 wallets=list(set(wallets));out=set()
 for _ in range(5):
  n0=len(out)
  for i in range(4):
   for (j,p),(k,q) in combinations(wallets,2):
    if i in (j,k)or j==k or p&q:continue
    ai=old[0] if i==0 else cold[i];aj=cold[j]|(old[j] if dominates_old(j,p)else set());ak=cold[k]|(old[k] if dominates_old(k,q)else set())
    if not all(x in ai and x in ak for x in hd[p]) or not all(x in ai and x in aj for x in hd[q]):continue
    rem=511^(p|q);v=rem
    while v:
     if v.bit_count()>=2 and v not in ai and all(x in aj and x in ak for x in hd[v]):
      # Distinct candidate, so genericity lets failure of strict improvement be the reverse strict comparison.
      bound=U if i==0 else H;assert v!=bound
      out.add((i,bound&~v,v&~bound));cold[i].add(v)
      if i==0:old[0].add(v);out.add((0,H,v))
     v=(v-1)&rem
  if len(out)==n0:break
 return out
