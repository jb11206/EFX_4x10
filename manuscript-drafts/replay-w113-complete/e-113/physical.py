"""Fresh labelled W113 W/J/K/L source census; hand theorem binds exactly the old centre-bank subfamily."""
from itertools import combinations as C
from collections import Counter
import json
def physical():
 g=set(range(9));edges={frozenset((0,1))}|{frozenset((i,j))for i in(0,1)for j in range(2,9)if(i,j)!=(1,8)};out=Counter()
 for p in edges:
  for tt in C(g-p,3):
   t=set(tt);x=g-p-t
   if {0,1}<=t or {0,1}<=x:continue
   for z in x:
    u=x-{z};ptr=2;r=[]
    for b in(p,t,u,{z}):
     cnt=len(b&set(range(2,8)));r.append(sum(1<<l for l in range(ptr,ptr+cnt))+sum(1<<l for l in b&{0,1,8}));ptr+=cnt
    out[113323,*r]+=1
 return out
if __name__=='__main__':
 n=physical();print(json.dumps(dict(worksheet=113,scope='any true centre payer, hot exterior triple at any actual row, deficient W width three',source_charts=len(n),labelled_boards=sum(n.values()),sources=[dict(j=j,s=s,count=n[s],route='archived core-bank theorem'if s[1]==3 else 'actual original price')for j,s in enumerate(sorted(n))]),sort_keys=True,separators=(',',':')))
