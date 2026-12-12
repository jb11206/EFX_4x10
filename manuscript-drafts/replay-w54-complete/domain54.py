from itertools import combinations as C,combinations_with_replacement as CR,permutations as P
from collections import Counter,defaultdict
from pathlib import Path
import json,gzip,base64,hashlib,glob
E=((0,4),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)); ei={e:i for i,e in enumerate(E)};sig=lambda m,a,b:(a,b) in ei and (m>>ei[a,b])&1
def threshold(m):
 for a,b,c,d in C(range(5),4):
  pairs=((sig(m,a,b),sig(m,c,d)),(sig(m,a,c),sig(m,b,d)),(sig(m,a,d),sig(m,b,c)))
  if any(all(x)for x in pairs)and any(not any(x)for x in pairs):return False
 return True
masks=[i for i in range(128)if threshold(i)]
A=[]
for p in P((1,2,3)):
 p=(0,*p,4);A.append([sum(1<<ei[tuple(sorted((p[a],p[b])))]for j,(a,b)in enumerate(E)if m>>j&1)for m in range(128)])
R=defaultdict(set);X=defaultdict(set);HN=lambda b:max(x.bit_count()for x in b)
for b in CR(masks,4):
 if b[1]==0 or b[0]|b[1]|b[2]|b[3]!=127 or any(tuple(sorted(m[x]for x in b))<b for m in A[1:]):continue
 (X if any(x&126==126 for x in b)else R)[HN(b)].add(b)
