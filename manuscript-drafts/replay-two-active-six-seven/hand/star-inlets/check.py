from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent
for n in (6,7):
 j=json.loads((D/f'original-{n}-star-keys.json').read_text());L=j['ledger'];R=j['racks'];frozen=n if n==6 else 7
 # Three nonzero bit flags: private A, private B, both. Choose actual statuses at *each* spoke.
 shapes=set()
 for word in product((1,2,3),repeat=n):
  if 1 not in word and 3 not in word or 2 not in word and 3 not in word:continue
  a,b=sorted((word.count(1),word.count(2)));shapes.add((a,b,word.count(3)))
 def key(a,b):
  A={tuple(e) for e in a};B={tuple(e) for e in b};U=A|B
  assert len(U)==n and len(set.intersection(*(set(e) for e in U)))==1
  return (*sorted((len(A-B),len(B-A))),len(A&B))
 listed={key(a,b) for _,a,b,*z in L};assert listed==shapes and len(listed)==len(L)
 full={k for k in shapes if k[0]==0};split=shapes-full
 assert len(full)==frozen and len(split)=={6:9,7:12}[n]
 assert {key(a,b) for _,a,b,*_,status in L if status=='full star'}==full
 assert {key(a,b) for _,a,b,*_,status in L if status=='open after previous tests'}==split
 projected=[]
 for _,choices in R:
  assert len(choices)==2 and key(*choices[0][:2])==key(*choices[1][:2])
  assert choices[0][:2]==choices[1][1::-1]
  projected.append(key(*choices[0][:2]))
  for a,b,rooms in choices:
   assert len({tuple(r)for r in rooms})==len(rooms)
   for t in rooms:
    assert len(t)==4 and all(type(g)==int and 0<g<512 for g in t) and sum(x.bit_count() for x in t)==9 and t[-1].bit_count()==1 and sum(t)==511
 assert len(projected)==len(split) and set(projected)==split
 select=sum(min(len(t[2]) for t in choices)for _,choices in R)
 assert select=={6:105,7:125}[n]
 if n==6:
  assert len(j['merged'])==8 and sum(len(r[2]) for r in j['merged'])==105
 print('Original',n,'spokes:',len(listed),'exhaustive two-author colour orbits =',len(full),'full +',len(split),'split;',select,'original source placements.')
