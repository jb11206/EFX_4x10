"""Finite conditional internal stock words. Base price simplification: drop a conditional sign only if its opposite is already a true current unit."""
from itertools import combinations as C,permutations
H=512
def more(s,rr,E):
 e=tuple(E);_,P,T,U,Z=s
 # Stock V for receiver c and disjoint true pair banks at the other two actual named owners. V's real heads must all be dominated by H at both actual bankers. Complete pairs of ordinary atoms automatically meet that test.
 units=set(rr);COLD=[set()for _ in range(4)];HOT=[set()for _ in range(4)]
 for i,a,b in units:
  if a==H:COLD[i].add(b)
  if b==H:HOT[i].add(a)
 for i in range(4):
  COLD[i]|={q for q in range(512)if q.bit_count()<=1}
 allV=[(v,[v^(1<<k)for k in range(9)if v>>k&1])for v in range(1,512)if 2<=v.bit_count()<=4];out=set()
 def norm(i,a,b):return(i,a&~b,b&~a)
 for a,b in C(e,2):
  if a&b:continue
  # Different funded owners of a,b. If suppressed as true, a unit is required; any universally true clause is discarded.
  for i,j in permutations(range(4),2):
   if a in COLD[i]or b in COLD[j]:continue
   prem=[(i,H,a)]if a not in HOT[i]else[];prem+=[(j,H,b)]if b not in HOT[j]else[]
   for c in set(range(4))-{i,j}:
    bound=U if c==0 else H
    for v,hd in allV:
     if v&(a|b)or v==bound or any(q not in COLD[i]or q not in COLD[j]for q in hd):continue
     head=norm(c,bound,v)
     if head in units:continue
     result=prem+([]if norm(c,v,bound) in units else[head])
     if len(result)<=2:out.add(tuple(sorted(result)))
 return [list(z)for z in sorted(out)]
def independent(s,terms,E):
 _,p,t,u,z=s;rs=set(terms);allcla=set();hot=lambda i,v:(i,v,H)in rs
 def norm(i,v,w):return(i,v&~w,w&~v)
 for k in range(4):
  budget=u if k==0 else H
  for v in range(1,512):
   if not 2<=v.bit_count()<=4 or v==budget or norm(k,budget,v)in rs:continue
   poss={}
   for i in range(4):
    if i==k:continue
    for g in range(9):
     if v>>g&1:
      head=v^(1<<g)
      if head.bit_count()>1 and (i,H,head) not in rs:break
    else:poss[i]=[a for a in E if not v&a and (i,H,a)not in rs]
   for i,j in C(poss,2):
    for a in poss[i]:
     for b in poss[j]:
      if a&b:continue
      # Testing the original internally EFX stock: k's lower budget buys all four singleton heads of the two supplied physical pairs; the bankers buy the others' singletons as well as every head of v.
      assert all((q.bit_count()==2 and b0!=k)for q,b0 in ((a,i),(b,j)))
      q=[(i,H,a),(j,H,b),norm(k,budget,v)]
      q=sorted(set(x for x in q if (x[0],x[2],x[1])not in rs))
      if len(q)<=2:allcla.add(tuple(q))
 return [list(z)for z in sorted(allcla)]
