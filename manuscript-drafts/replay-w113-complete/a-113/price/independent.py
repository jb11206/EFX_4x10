"""Enumerate all old physical width-two boards, no imported source module or thermal tape."""
from itertools import combinations as choose, permutations
from collections import Counter
import json
I=frozenset(range(9));O=I-{0,1};Rg=set(range(2,8));H=512
def masks(s):return sum(1<<g for g in s)
def census():
 allpairs={frozenset([0,1]),*(frozenset([0,x])for x in O),*(frozenset([1,x])for x in Rg)}
 assert len(allpairs)==14
 cnt=Counter();book=Counter();roles={}
 for U in map(frozenset,choose(I,2)):
  for free in sorted(I-U):
   z={free};X=U|z;rest=I-X
   for n in (2,3):
    for P in map(frozenset,choose(rest,n)):
     T=rest-P
     cnt['all']+=1
     if any(len(w)==2 and w not in allpairs for w in(P,T)):cnt['actual funded pair absent']+=1;continue
     if any(len(w)==3 and w<=O for w in(P,T)):cnt['pure old triple cold']+=1;continue
     if any(len(w)>2 and {0,1}<=w for w in(P,T)):cnt['wide bank exposes centre']+=1;continue
     if {0,1}<=X:cnt['padded centre replacement']+=1;continue
     if all(X-{g}not in allpairs for g in X):cnt['complete append']+=1;continue
     if free in (0,1):
      assert U<=O and len(P)==2 and len(T)==4 and len(P&{0,1})==1 and T<=O
      # R is a two-leaf pair, r=free is hub. Every r+t with t in R lies in X; for t outside R, W(r+t)<W(R+t)<H.
      cnt['free hub has no W-spoke']+=1;continue
     assert len(P)==2 and len(T)==4 and len(U&{0,1})==len(P&{0,1})==1 and T<=O
     k=next(iter(U&{0,1})),next(i for i,v in enumerate((P,T,U,z))if 8 in v);words=(P,T,U,z)
     if k not in roles:
      possible=[]
      for image in permutations(sorted(Rg)):
       pi={**dict(zip(sorted(Rg),image)),0:0,1:1,8:8}
       possible.append(tuple(masks({pi[g]for g in w})for w in words))
      roles[k]=min(possible)
     book[roles[k]]+=1;cnt['marked old']+=1
 assert cnt['all']==8820 and sum(v for k,v in cnt.items()if k!='all')==cnt['all'] and cnt['marked old']==390 and len(book)==7
 return {'counts':dict(sorted(cnt.items())),'source_table':[{'id':i,'old':[u,p,t,512],'spare':z,'multiplicity':book[p,t,u,z]}for i,(p,t,u,z)in enumerate(sorted(book))]}
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))
