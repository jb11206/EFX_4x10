"""Five funded pairs: credit only the published original-price dispatch and named whole-source hand exits."""

import json,sys,hashlib
from collections import Counter
from functools import lru_cache as memo
from itertools import combinations as choose, permutations
G=frozenset("012345678")
def menu(S,k):return [frozenset(c) for c in choose(sorted(S),k)]
P,T,F=(menu(G,k) for k in (2,3,4))
def read(s):return frozenset(frozenset(e) for e in s.split(","))
def heads(s):return [s-{g} for g in s]
def search(A,B):
 books=(A,B)
 d=[{g:sum(g in e for e in b) for g in G} for b in books]
 @memo(None)
 def paid(r,s):return any(e<=s for e in books[r])
 def passes(s):return not paid(0,s)
 tri=[z for z in T if all(e in A for e in heads(z))]
 banks=[e for e in B if all(e&z for z in tri)]
 @memo(None)
 def ge(r,x,y):
  if x&y:return ge(r,x-y,y-x)
  if len(x)<len(y):return False
  if not y:return True
  # Injection comparing genuine singleton values via strict degree order.
  if any(all(d[r][g]>d[r][h] for g,h in zip(q,sorted(y))) for q in permutations(x,len(y))):return True
  if len(y)==1 and paid(r,x):return True
  if len(y)==2 and not paid(r,y) and paid(r,x):return True
  return len(x)==3 and len(y)==2 and any(x-{g} in books[r] and any(d[r][g]>d[r][h] for h in y) for g in x)
 @memo(None)
 def two_reserves(z):
  # z an actually funded tripod at a pairless row; A never pays its pairheads.
  for e in A:
   if e&z:continue
   for f in B:
    if f&(z|e):continue
    if all(q not in B or ge(1,f,q) for q in heads(z)):return True
  return False
 @memo(None)
 def complete(t,basis):
  # K:t stays funded. B:basis is paid and buys all actual t heads.
  for x in menu(G-t,3):
   y=G-t-x
   if not paid(0,x) or not ge(1,y,basis):continue
   if any(q in A and not ge(0,x,q) for q in heads(y)):continue
   if any(q in B and not ge(1,y,q) for q in heads(x)):continue
   return True
  return False
 result=set()
 for w in (3,4):
  for s in (T if w==3 else F):
   if not passes(s):continue
   for t in (T+F if w==3 else T):
    if s&t or not passes(t):continue
    v=G-s-t
    if not ((len(v)==2 and v in banks) or (len(v)==3 and passes(v))):continue
    if len(t)==3 and two_reserves(t):continue
    if w==3:
     es=[e for e in banks if e<=s and passes(G-e-t)]
     if not es:continue
     if len(t)==3 and (complete(t,v) or all(complete(t,e) for e in es)):continue
    else:
     if complete(t,v):continue
     # At least one real B veto X must escape both of these explicit exits,
     # OR (all B vetoes close and D cannot fund any S trio) the real K veto X
     # must escape both bank choices below.
     b_possible=any(passes(G-x-t) and not complete(t,x) for x in heads(s))
     k_possible=any(not two_reserves(x) and passes(G-v-x) for x in heads(s))
     if not (b_possible or k_possible):continue
    result.add((s,t,v))
 return len(result)
raw= open(sys.argv[1],"rb").read()
assert hashlib.sha256(raw).hexdigest()=="614e77e22251cc9a9fd6d04829d4475e2661967097a3f626bf5f1f56a82a2f8c"
# Load only pure graph functions from independent check, not its CLI and output.
import pathlib
p=pathlib.Path(__file__).with_name('five-independent.py')
libs={}
exec(compile(p.read_text().split('from hashlib import sha256')[0],str(p),'exec'),libs)
canon,sorted_edges=libs['canon'],libs['sorted_edges']
records=json.loads(raw)
assert len(records)==80 and all(r['widthA'] and r['widthB'] for r in records)
rows=[]; stats={}; detail=Counter()
for r in records:
 a,b=map(read,[r['activeA'],r['activeB']]);x,y=search(a,b),search(b,a)
 def fits(a,b):
  triangles=[t for t in T if all(q in a for q in heads(t))]
  return any(all(e&t for t in triangles) for e in b)
 s=tuple(sorted(tuple(sorted(e)) for e in a|b));vs=sorted(set(sum(s,())))
 q=canon(len(vs),sorted_edges(s,{j:i for i,j in enumerate(vs)}))
 shape=' '.join(''.join(map(str,e))for e in q)
 if not(x and y):
  status='retained-source-no-room'
  tag=not(fits(a,b) and fits(b,a))
  print('closed-source:',shape,r['activeA'],r['activeB'],'triangle-overlap',tag)
 elif r['cover']==1 and max(len(a),len(b))==5: status='full-author-star'
 elif r['cover']>1 and not r['distinct_banks']:
  status='common-payer-nonstar'
  a0,b0=(a,b)if len(a)>=len(b)else(b,a)
  assert len(a0)==5 and all(f&e for f in b0 for e in a0)
 else:status='open-by-these-checks'
 item=[shape,r['activeA'],r['activeB'],r['repeat'],x,y,status]
 rows.append(item); stats.setdefault(shape,Counter())[status]+=1; detail[status,r['repeat']]+=1
print('physical key | attempted proof-path status')
for k,c in sorted(stats.items()):print(k,' | ',sorted(c.items()))
print('totals by status and repeats',sorted(detail.items()))
assert sum(c for (k,_),c in detail.items() if k=='open-by-these-checks')==67
assert sum(c for (k,_),c in detail.items() if k=='retained-source-no-room')==5
assert sum(c for (k,_),c in detail.items() if k=='full-author-star')==5
assert sum(c for (k,_),c in detail.items() if k=='common-payer-nonstar')==3
ledger=''.join(json.dumps(row,separators=(',',':'))+'\n'for row in sorted(rows))
print('PASS: ledger SHA-256',hashlib.sha256(ledger.encode()).hexdigest())
if len(sys.argv)>2:
 pathlib.Path(sys.argv[2]).write_text(ledger)
