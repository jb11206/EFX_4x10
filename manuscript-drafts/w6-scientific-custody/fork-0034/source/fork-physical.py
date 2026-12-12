"""Actual fork 0034, only the four proved source words; no programme-wide census."""
from itertools import combinations as choose, permutations
I=tuple(range(9));a,b,c,d,e,u,v,x,y=I
rows=tuple(range(4)); W,A,C,D=rows; H=(9,); P=(a,b);Q=(b,c);R=(d,e)
def rem(s,t):return tuple(sorted(set(s)-set(t)))
def heads(s):return choose(s,len(s)-1)
def shape(k):
 p=[
    ((b,d,e),(b,d),(u,v,x),(a,c,y),e),
    ((a,d,e),(a,d),(c,u,v),(b,x,y),e),
    ((a,c,x,y),(a,c,x),(d,e),(b,u,v),y),
    ((b,v,x,y),(b,v,x),(d,e),(a,c,u),y),
 ][k]
 S,M,V,T,z=p
 assert len(set(S+V+T))==9 and set(S)==set(M+(z,))
 return p
def vect(i,L,R):
 return tuple(((a in L)-(a in R)) if j==i else 0
              for j in rows for a in range(10))
def catalogue(k,enc,mode='NSW',led=None):
 if led is None:led=[]
 S,M,V,T,z=shape(k); old=(M,V,T,H)
 def weak(i,L,R):return enc(vect(i,L,R),True)
 def strict(i,L,R):return enc(vect(i,R,L),False)
 def rec(bucket,c,rr=None):led.append((bucket,rr));return c
 seen=set(); seenpart=set()
 def layout(rr,partial=False):
  rr=tuple(tuple(sorted(s))for s in rr)
  X=set().union(*map(set,rr));assert len(X)==sum(map(len,rr)) and rr.count(H)==1
  assert X<=set(range(10))
  if not partial:assert X==set(range(10))
  return rr
 def failure(rr):
  return tuple(strict(i,T0,rr[i])for i in rows for j in rows if i!=j
                     for T0 in heads(rr[j]) if T0)
 def full(pieces,bucket,fixed=None):
  pieces=tuple(tuple(sorted(s))for s in pieces)
  for rr in permutations(pieces):
   if fixed and any(rr[i]!=s for i,s in fixed):continue
   rr=layout(rr)
   if rr in seen:continue
   seen.add(rr)
   yield rec(bucket,failure(rr),rr)
 def partial(rr,bucket,improve=False):
  rr=layout(rr,True)
  key=(rr,improve)
  if key in seenpart:return None
  seenpart.add(key)
  if improve:
   assert rr[W]!=H
   return rec(bucket,(weak(W,M,rr[W]),)+tuple(strict(i,H,rr[i])for i in(A,C,D))+failure(rr),rr)
  return rec(bucket,tuple(strict(i,H,rr[i])for i in rows)+failure(rr),rr)
 for i in rows:
  for g in I:
   yield rec('positive',(strict(i,(g,),()),))
   yield rec('favourite',(strict(i,H,(g,)),))
  for edge in choose(I,2):
   yes=(i,edge) in ((W,P),(W,Q),(A,R))
   yield rec('pair',(weak(i,edge,H) if yes else strict(i,H,edge),))
 for i,L0 in ((A,V),(C,T)):
  yield rec('old-funded',(weak(i,L0,H),))
 yield rec('old-deficit',(strict(W,H,M),))
 for g in I:yield rec('old-atom-floor',(strict(W,M,(g,)),))
 for g in M:yield rec('real-spare',(weak(W,(g,),(z,)),))
 for i in rows:
  for j in rows:
   if i!=j:
    for U in heads(old[j]):
     if U:yield rec('actual-old-efx',(weak(i,old[i],U),))
 if k<2:
  yield rec('actual-veto',(strict(A,R,V),))
 else:
  payC=[X for X in heads(S)if set(X)&set(P) and set(X)&set(Q)]
  yield rec('actual-veto',tuple(strict(A,X,R)for X in heads(S))+tuple(strict(C,X,T)for X in payC))
 if 'N' in mode:
  # Retain any actual native pair word as a physical room; all actual seats.
  for e0 in (P,Q,R):
   rest=rem(I,e0)
   for size in (2,3):
    for U in choose(rest,size):
     yield from full((e0,U,rem(rest,U),H),'native-full')
 if 'W' in mode:
  # Use an actual old / actual closest claimed receipt as an anchor.
  anchors={M,V,T}
  anchors.update(heads(S))
  for X in sorted(anchors):
   rest=rem(I,X)
   for size in range(1,len(rest)//2+1):
    for U in choose(rest,size):
     yield from full((X,U,rem(rest,U),H),'anchor-full')
 if 'F' in mode:
  # Balanced changed seats anchored by one physical old pool head / packet.
  anchors={U for U in (M,V,T,*heads(S))if len(U)==3}
  for X in sorted(anchors):
   rest=rem(I,X)
   for U in choose(rest,3):
    yield from full((X,U,rem(rest,U),H),'anchor-balanced')
 if 'S' in mode:
  # Native-pair stocks, one (or both) of the physical native recipients kept.
  for i,e0 in ((W,P),(W,Q),(A,R)):
   rest=rem(I,e0)
   for U in choose(rest,3):
    for V0 in choose(rem(rest,U),3):
     for j,l in permutations(rem(rows,(i,)),2):
      rr=[H]*4;rr[i],rr[j],rr[l]=e0,U,V0
      tmp=partial(rr,'native-stock')
      if tmp is not None:yield tmp
   for j,e1 in ((W,P),(W,Q),(A,R)):
    if i==j or set(e0)&set(e1):continue
    for U in choose(rem(rest,e1),3):
     for k0 in rem(rows,(i,j)):
      rr=[H]*4;rr[i],rr[j],rr[k0]=e0,e1,U
      tmp=partial(rr,'two-native-stock')
      if tmp is not None:yield tmp
 if 'M' in mode:
  # Actual old eligible upper bound, not a one-free-only maximum.
  # At least one real old funded ordinary packet retained by its true owner.
  for i,bank in ((A,V),(C,T)):
   other=C if i==A else A
   left=rem(I,bank)
   for U in choose(left,3):
    for G in choose(rem(left,U),3 if len(bank)==2 else 2):
     rr=[H]*4;rr[W],rr[i],rr[other]=U,bank,G
     tmp=partial(rr,'eligible-maximum',True)
     if tmp is not None:yield tmp
