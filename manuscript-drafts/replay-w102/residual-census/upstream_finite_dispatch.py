"""Exact-eight two-active, literal source-room dispatch. Only standard library required.
python3 -IB finite_dispatch.py two-active.json [--ledger]
"""
import json,sys,hashlib
from collections import Counter
from functools import lru_cache as memo
from itertools import combinations as choose, permutations
data=open(sys.argv[1],"rb").read()
assert hashlib.sha256(data).hexdigest()=="6e5e3bd411e44d3964bffe087fd2843b2ab5a229444e0cdafa0a53547f717c1b"
records=json.loads(data)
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
kept=[r for r in records if r["widthA"] and r["widthB"]]
assert len(records)==837 and len(kept)==829
tot=Counter(); ledger=[]
for rec in kept:
 a,b=map(read,[rec["activeA"],rec["activeB"]]);x=search(a,b);y=search(b,a) if x else None
 ok=bool(x and y);tot[(rec["cover"],rec["repeat"],ok)]+=1
 ledger.append([rec["activeA"],rec["activeB"],x,y])
 if "--ledger" in sys.argv:print(json.dumps(ledger[-1],separators=(",",":")))
h=hashlib.sha256(json.dumps(ledger,separators=(",",":")).encode()).hexdigest()
for k,n in sorted(tot.items()):print(k,n)
assert (tot[2,2,False],tot[2,2,True],tot[3,2,False],tot[3,2,True])==(5,128,100,128)
assert h=="13ecfce86d8974383d6e541182818beb7cdb282290437241732645f0d540f67f"
print("PASS",h)
