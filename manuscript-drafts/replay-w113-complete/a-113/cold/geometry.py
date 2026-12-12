"""Fresh finite labelled original room checks for the D-true half. No imported worker roster."""
from itertools import combinations as C, permutations
from collections import Counter
import json
I=frozenset(range(9));F=frozenset(range(2,9));E={frozenset([0,1]),*(frozenset([0,x])for x in F),*(frozenset([1,x])for x in F if x!=8)}
def mask(s):return sum(1<<g for g in s)
def canonical(P,T,U,f):
 return min(tuple(mask({pi.get(x,x)for x in room})for room in(P,T,U,{f}))for image in permutations(range(2,8))for pi in[dict(zip(range(2,8),image))])
def audit():
 d={};acount=Counter();dcount=Counter();cache=set()
 for width in (2,3,4):
  count=Counter()
  for U in map(frozenset,C(I,width)):
   for f in I-U:
    X=U|{f};rem=I-X
    for n in range(2,len(rem)//2+1):
     for P in map(frozenset,C(rem,n)):
      T=rem-P;count['physical_inputs']+=1
      if any(len(q)==2 and q not in E for q in(P,T)):count['unpaid_exact_bank']+=1;continue
      if any(len(q)==3 and q<=F for q in(P,T)):count['cold_exact_triple_bank']+=1;continue
      if all((len(X-{g})==2 and X-{g}not in E)or(len(X-{g})==3 and X-{g}<=F) for g in X):
       new=(X,P,T,{'h'});old=(U,P,T,{'h'});assert (X|P|T)==I
       # For each of the 30 actual rival deletion heads: old room and enlarged own budget, or the new universally cold pair/triple head and a genuinely funded old observer.
       for i,own in enumerate(new):
        for j,q in enumerate(new):
         if i==j:continue
         for g in q:
          if j==0:assert i!=0 and (len(q-{g})==2 and q-{g}not in E or len(q-{g})==3 and q-{g}<=F)
          else:assert old[j]==q and old[i]<=own
          count['append_heads']+=1
       count['complete_append']+=1;continue
      assert width!=3
      if width==2:
       assert T<=F and len(P)==2 and len(T)==4 and len(X&{0,1})==1
       if f not in F:assert U<=F;count['free_hub_exit']+=1;continue
       k=(next(iter(U&{0,1})),next(i for i,room in enumerate((P,T,U,{f}))if 8 in room))
       if k not in cache:cache.add(k);d[k]=canonical(P,T,U,f)
       acount[d[k]]+=1;count['signed']+=1;continue
      assert width==4 and len(P)==len(T)==2 and P&T==set() and X<=F
      # Keep each old pair labelled during whole-board enumeration. Sort complete continuing ROLES only now by the hub label, never W or a payer independently.
      if 1 in P:P1,T1=T,P
      else:P1,T1=P,T
      assert 0 in P1 and 1 in T1 and 8 not in T1
      k=next(i for i,room in enumerate((P1,T1,U,{f}))if 8 in room)
      if k not in cache:cache.add(k);d[k]=canonical(P1,T1,U,f)
      dcount[d[k]]+=1;count['signed_before_role_swap']+=1
  assert sum(v for k,v in count.items()if k not in ('physical_inputs','append_heads'))==count['physical_inputs']
  d['w'+str(width)]=dict(sorted(count.items()))
 assert sum(acount.values())==390 and len(acount)==7 and sum(dcount.values())==360 and len(dcount)==3 and all(n%2==0 for n in dcount.values())
 return {'labelled':{k:v for k,v in d.items()if isinstance(k,str)},'A':[list(t)+[n]for t,n in sorted(acount.items())],'D':[list(t)+[n//2]for t,n in sorted(dcount.items())]}
if __name__=='__main__':print(json.dumps(audit(),sort_keys=True,indent=2))
