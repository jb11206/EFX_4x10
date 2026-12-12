"""Second direction: enumerate a true outside payer and paid leftover edge FIRST,
then verify physical new faces instead of iterating arbitrary two new anchors.
Rebuild raw no-full/one-essential supports without importing the first checker."""
from itertools import permutations, product, combinations
from functools import lru_cache
from collections import Counter
import contextlib,runpy,io
from pathlib import Path
V=frozenset(range(4));edges=tuple(combinations(range(4),2));edges=tuple(frozenset(t) for t in edges)
ab,ac,ad,bc,bd,cd=range(6)
def key(E):return edges.index(frozenset(E))
op=[key(V-e) for e in edges]
pay=lambda m,e:bool(m & (1<<e))
# Actual row examples for all members of the 23-key universe (and independent
# necessary cardinality via equal matching sums on four physical labels).
row=set()
for v in product(range(-5,6),repeat=4):
 vals=[sum(v[g] for g in e) for e in edges]
 if vals[cd]<0 and all(vals):row.add(sum(1<<j for j in range(5) if vals[j]>0))
necessary={m for m in range(32) if not(any(pay(m,e) and pay(m,op[e]) for e in range(6)) and any(not pay(m,e) and not pay(m,op[e]) for e in range(6)))}
assert row==necessary and len(row)==23
A=list(permutations(V));A=[p for p in A if {p[0],p[1]}=={0,1}]
assert len(A)==4
act=[{m:sum((1<<key((p[x] for x in e))) for k,e in enumerate(edges[:5]) if pay(m,k)) for m in row} for p in A]
@lru_cache(None)
def canon(S):return min(tuple(sorted(f[m] for m in S)) for f in act)
old7={(3,9,10,20),(2,9,10,20),(2,3,9,20),(3,9,11,20),(3,10,11,20),(2,2,9,20),(2,9,11,20)}
mult=Counter();Erow={}
for M in product(sorted(row-{31}),repeat=4):
 if M[0]|M[1]|M[2]|M[3]!=31 or M.count(0)>1:continue
 Cc=canon(tuple(sorted(M)))
 if Cc in old7:continue
 pairs=[{x,y} for x,y in permutations(V,2) if any(pay(M[x],q) and pay(M[y],op[q]) for q in (ac,ad,bc,bd))]
 if not pairs or len(set.intersection(*pairs))!=1:continue
 mult[Cc]+=1
 if M==Cc:Erow[Cc]=next(iter(set.intersection(*pairs)))
assert len(Erow)==len(mult)==398 and sum(mult.values())==27984
# Ascending physical vertex orders with no paid pair becoming cold when
# its single endpoint is replaced by a dearer singleton. Independently
# generates the necessary rank superset.
@lru_cache(None)
def allowed(m):
 out=[]
 for p in permutations(V):
  t={x:i for i,x in enumerate(p)}
  if all(pay(m,key({w,y})) for e in edges if pay(m,key(e)) for w in e for x in e-{w} for y in V-{w} if t[y]>=t[x]):
   out.append(t)
 assert out
 return out
@lru_cache(None)
def good(M,f,p,i,j):
 outsiders=V-{i,j}
 if any(pay(M[k],p) for k in outsiders):return True
 # Physical word: marked vertices 0..3, disjoint actual pad pairs 4,5 and 6,7,
 # spare ordinary good 8 and actual bare h=9. Relabelling the five isolates
 # realises every actual pad choice.
 for x,y in permutations(V-edges[p]):
  for u in allowed(M[i]):
   for v in allowed(M[j]):
    success=False
    for k in outsiders:
     for e in edges:
      if not pay(M[k],key(e)):continue
      for a,b in permutations(V-e):
       if u[a]<u[x] or v[b]<v[y]:continue
       left={a,4,5};right={b,6,7};bare=next(iter(V-{k,i,j}))
       W={i:left,j:right,k:e,bare:{9}}
       assert set(W)==V and set.union(*(set(t) for t in W.values()))==set(range(10))-{8} and sum(len(t) for t in W.values())==9
       assert all(len((T-{g})&V)<=1 for T in (left,right) for g in T)
       success=True;break
      if success:break
     if success:break
    if not success:return False
 return True
def gate(M,f):
 others=V-{f}
 for p in range(5):
  B={b for b in others if pay(M[b],p)}
  if not B:continue
  q=op[p]
  if not pay(M[f],p) and (any(pay(M[j],q) for j in others) or any(not good(M,f,p,i,j) for i,j in combinations(others,2))):return False
  if q!=cd and not pay(M[f],q):return False
  if any(not good(M,f,p,b,r) for b in B for r in others-{b}):return False
 return True
ok={M for M,f in Erow.items() if gate(M,f)}
with contextlib.redirect_stdout(io.StringIO()):
 first=runpy.run_path(str(Path(__file__).with_name('check.py')))
assert ok==first['S']
assert len(ok)==306 and sum(mult[M] for M in ok)==19968
print('independent raw reconstruction:',sum(mult.values()),'fixed-core ordered over',len(mult),'one-indispensable keys')
print('exchanged sources',len(ok),'fixed-core ordered',sum(mult[M] for M in ok))
print('PASS: identical 306-key set via independent row census, shifted orders and true outside paid pair first; all new tripod words protect their physical faces.')
