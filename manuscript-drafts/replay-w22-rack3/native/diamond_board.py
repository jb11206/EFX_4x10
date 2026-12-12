"""Actual width-three old W rooms for the residual matched two-active five-key diamond."""
from itertools import combinations as choose, permutations
a,b,c,d,u,v,k,l,z,h=(1<<i for i in range(10));P=a|c;Q=b|d
E=(a|b,a|c,a|d,b|c,b|d);L=(u,v,k,l,z)
heads=lambda m:[m^(1<<i)for i in range(10)if m>>i&1]
def norm(rr,q,p,delta):return (rr,q&~p,p&~q,delta)
def literal(rooms,stock):
 assert type(stock)==bool and len(rooms)==4 and rooms.count(h)==1 and all(type(q)==int and 0<q<=h for q in rooms)
 assert all(not(q&p)for q,p in choose(rooms,2)) and (stock or sum(rooms)==1023)
 for r,q in enumerate(rooms):
  if stock and q!=h:yield r,q,h
  for s,p in enumerate(rooms):
   if r!=s:
    for m in heads(p):
     if m:yield r,q,m
def rack(pt):
 # (Wmask, mandatory D funding, allowed D funding, W:R,D:U,K:V,spare).
 if pt in(1,2):
  p=b if pt==1 else d;q=Q^p;return 29,2,31,P,p|u|v,q|k|l,z
 if pt in(3,4):
  if pt==3:return 21,11,11,P,b|u|v,d|k|l,z
  return 21,11,11,a|z,b|u|v,d|k|l,c
 if pt==5:return 25,6,7,P,d|u|v,b|k|l,z
 if pt in(6,7):return 25,6,7,(a|c if pt==6 else c|d),u|v|z,b|k|l,(d if pt==6 else a)
 raise ValueError(pt)
def source(pt):
 wm,dm,da,R,U,V,free=rack(pt);S=R|free;ax=[];dis=[]
 def ge(r,x,y):return (r,x,y,0)
 def gt(r,x,y):return (r,x,y,1)
 for r in range(4):
  for g in range(9):ax.extend([gt(r,1<<g,0),gt(r,h,1<<g)])
  for aa,bb in choose(range(9),2):
   g=(1<<aa)|(1<<bb);j=E.index(g)if g in E else 5
   lo=(wm,dm,0,0)[r];hi=(wm,da,0,0)[r]
   if lo>>j&1:ax.append(gt(r,g,h))
   elif not(hi>>j&1):ax.append(gt(r,h,g))
 for r,lo,hi in[(0,wm,wm),(1,dm,da)]:
  warm={e for j,e in enumerate(E)if lo>>j&1};maybe={e for j,e in enumerate(E)if hi>>j&1}
  for aa,bb in permutations(range(9),2):
   if any(((1<<aa)|(1<<j))in warm and ((1<<bb)|(1<<j))not in maybe for j in range(9)if j not in(aa,bb)):
    ax.append(gt(r,1<<aa,1<<bb))
 old=(R,U,V,h)
 ax+= [(r,X,Y,0)for r,X in enumerate(old)for s,J in enumerate(old)if r!=s for Y in heads(J)if Y]
 ax.extend([gt(0,h,R),gt(1,U,h),gt(2,V,h)]);ax.extend(gt(0,R,1<<g)for g in range(9))
 for X in heads(S):
  if X!=R:ax.append(gt(0,R,X))
 # True two-active width-three append: the veto must be the unique other active,
 # since both genuine pairless rows fund and can afford every actual pair.
 dis.append([gt(1,X,U)for X in heads(S)if X in E and da>>(E.index(X))&1])
 # Independent role-local physical isolate permutations within each old room.
 for r,X in [(1,U),(2,V)]:
  ls=[g for g in L if g&X]
  ax.extend(gt(r,x,y)for x,y in zip(ls,ls[1:]))
 # Actual omitted-row pair matching on all four marks.
 for ids in choose(L,3):
  for r in(2,3):ax.append(gt(r,h,sum(ids)))
 # Fixed-R, true continuing-budget secondary; retain the other funded room and
 # swap one atom for the genuine spare only when all new literal heads are safe.
 for r,X in [(1,U),(2,V)]:
  for i0 in range(9):
   i=1<<i0
   if not(i&X):continue
   N=(X^i)|free
   tail=[ge(r,i,free)]
   for rr,Z in enumerate(old):
    if rr==r:continue
    for H in heads(N):
     if H and H not in heads(X):tail.append(gt(rr,H,Z))
   dis.append(tail)
 # True pairquiet tripod recuts. Any two different external payers and one real
 # bank give stock; W may improve as the original designate if it affords Y heads.
 for j,bank in enumerate(E):
  pool=[g for g in range(9)if not(bank>>g&1)];quiet=[]
  for ss in choose(pool,3):
   X=sum(1<<g for g in ss)
   if not any(X&e==e for e in E):quiet.append(X)
  for X in quiet:
   for Y in quiet:
    if X&Y:continue
    for rr in (0,1):
     if not((wm if rr==0 else da)>>j&1):continue
     for r1,r2 in permutations([r for r in range(4)if r!=rr],2):
      dis.append([gt(rr,h,bank),gt(r1,h,X),gt(r2,h,Y)])
    if not(da>>j&1)or X==R:continue
    dis.append([gt(1,h,bank),gt(2,h,Y),ge(0,R,X)]+[gt(0,H,X)for H in heads(Y)])
 # The actual unallocated good appended to each holder in turn is a physically
 # complete allocation. All four full literal denials are genuine.
 for r in range(4):
  B=list(old);B[r]|=free
  # The bare holder may gain a pad. Here the exact literal test is not collapsed.
  c0=[gt(rr,Z,X)for rr,X in enumerate(B)for s,J in enumerate(B)if rr!=s for Z in heads(J)if Z and X!=Z]
  dis.append(c0)
 return [[k]for k in sorted(set(ax))]+[list(v)for v in sorted(set(tuple(sorted(set(g)))for g in dis))]
def board(pt,words):
 ds=source(pt);ds.extend([(r,p,q,1)for r,q,p in literal(rr,stock)if p!=q]for rr,stock in words)
 ds=[sorted(set(norm(*k)for k in cl))for cl in ds];keys=sorted(set(k for cl in ds for k in cl));ix={k:j+1 for j,k in enumerate(keys)}
 return keys,[[ix[k]for k in cl]for cl in ds]
