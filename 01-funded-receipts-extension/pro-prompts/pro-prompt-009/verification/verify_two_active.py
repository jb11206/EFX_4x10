#!/usr/bin/env python3
"""Exact, solver-free replay for Worksheet 9: the two-active eighteen-pair boundary.
See TWO-ACTIVE-PROOF.md for source semantics and exhaustion.
Only Python standard-library integer and finite-set operations are used.
"""
from itertools import combinations
from functools import lru_cache
from collections import Counter
import json
if not __debug__:
 raise RuntimeError("Run this exact checker with assertions enabled, without -O.")
G=(1<<9)-1
pairs=list(combinations(range(9),2))
PS=[(1<<a)|(1<<b) for a,b in pairs]
PI={p:i for i,p in enumerate(PS)}
subs={k:[sum(1<<x for x in c) for c in combinations(range(9),k)] for k in (2,3,4)}
inside=[sum(1<<i for i,p in enumerate(PS) if p&s==p) for s in range(512)]
atoms=[tuple(i for i in range(9) if s>>i&1) for s in range(512)]
def heads(s):return tuple(s^(1<<i) for i in atoms[s])
def search(A,B,details=False):
 books=(A,B)
 banksets=tuple(tuple(p for i,p in enumerate(PS) if b>>i&1) for b in books)
 d=tuple(tuple(sum(1 for p in banksets[r] if p>>i&1) for i in range(9)) for r in range(2))
 def paid(r,s):return bool(books[r]&inside[s])
 def passes(s):return not paid(0,s)
 @lru_cache(None)
 def ge(r,x,y):
  common=x&y
  if common:return ge(r,x^common,y^common)
  if x.bit_count()<y.bit_count():return False
  if not y:return True
  dx=sorted((d[r][g] for g in atoms[x]),reverse=True)
  dy=sorted((d[r][g] for g in atoms[y]),reverse=True)
  if all(a>b for a,b in zip(dx,dy)):return True
  if y.bit_count()==1 and paid(r,x):return True
  if y.bit_count()==2 and not paid(r,y) and paid(r,x):return True
  return x.bit_count()==3 and y.bit_count()==2 and any(
    paid(r,x^(1<<g)) and any(d[r][g]>d[r][h] for h in atoms[y]) for g in atoms[x])
 @lru_cache(None)
 def two_reserves(z):
  for e in banksets[0]:
   if e&z:continue
   for f in banksets[1]:
    if f&(z|e):continue
    if all(not paid(1,q) or ge(1,f,q) for q in heads(z)):return True
  return False
 @lru_cache(None)
 def complete(t,basis):
  remain=G^t
  for x in subs[3]:
   if x&remain!=x:continue
   y=remain^x
   if not paid(0,x) or not ge(1,y,basis):continue
   if any(paid(0,q) and not ge(0,x,q) for q in heads(y)):continue
   if any(paid(1,q) and not ge(1,y,q) for q in heads(x)):continue
   return True
  return False
 result=[]
 for w in (3,4):
  for s in subs[w]:
   if not passes(s):continue
   for t in (subs[3]+subs[4] if w==3 else subs[3]):
    if s&t or not passes(t):continue
    v=G^s^t
    if not ((v.bit_count()==2 and paid(1,v)) or (v.bit_count()==3 and passes(v))):continue
    if t.bit_count()==3 and two_reserves(t):continue
    es=[]
    if w==3:
     es=[e for e in banksets[1] if e&s==e and passes(G^e^t)]
     if not es:continue
     if t.bit_count()==3 and (complete(t,v) or all(complete(t,e) for e in es)):continue
    else:
     if complete(t,v):continue
     b_possible=any(passes(G^x^t) and not complete(t,x) for x in heads(s))
     k_possible=any(not two_reserves(x) and passes(G^v^x) for x in heads(s))
     if not (b_possible or k_possible):continue
    result.append(dict(S=s,T=t,V=v,E=es))
 return result if details else bool(result)
def cover(book):
 for k in range(10):
  for c in combinations(range(9),k):
   mask=sum(1<<i for i in c)
   if all(p&mask for i,p in enumerate(PS) if book>>i&1):return k

# Every actual no-K4 additive row with 8--10 edges is of one of these types.
TYPES=tuple((r,s) for r in range(8) for s in range(r+1) if 8<=1+r+s<=10)
EXPECTED=(2926,7160,2480,7413,13305,2340,7480,13762,2800,7555,15260)

def rooted_book(a,b,R,C):
    edges={(1<<a)|(1<<b)}
    edges.update((1<<a)|(1<<x) for x in R)
    edges.update((1<<b)|(1<<x) for x in C)
    return sum(1<<PI[e] for e in edges)

def all_labelled_books():
    out=set()
    for r,s in TYPES:
        for a in range(9):
            for b in range(9):
                if a==b: continue
                exterior=tuple(g for g in range(9) if g not in (a,b))
                for R in combinations(exterior,r):
                    for C in combinations(R,s):
                        out.add(rooted_book(a,b,R,C))
    return tuple(sorted(out))

def main():
    import hashlib
    books=all_labelled_books()
    assert len(TYPES)==11
    assert len(books)==70065, len(books)
    print("Labelled second-row books:",len(books),flush=True)
    print("r s edges candidates first_source_impossible reverse_source_impossible survivors",flush=True)
    digest=hashlib.sha256()
    totals=Counter()
    rows=[]
    for index,(r,s) in enumerate(TYPES):
        A=rooted_book(0,1,range(2,2+r),range(2,2+s))
        counts=Counter()
        for B in books:
            if (A|B).bit_count()!=18:continue
            counts["candidates"]+=1
            # Sources are selected independently; their pairless owners are never identified.
            if not search(A,B):
                code=0
                counts["first_source_impossible"]+=1
            elif not search(B,A):
                code=1
                counts["reverse_source_impossible"]+=1
            else:
                code=2
                counts["survivors"]+=1
            digest.update(f"{r},{s},{B},{code}\n".encode("ascii"))
        assert counts["candidates"]==EXPECTED[index], ((r,s),counts)
        assert counts["survivors"]==0, ((r,s),counts)
        assert counts["first_source_impossible"]+counts["reverse_source_impossible"]==counts["candidates"]
        row=(r,s,1+r+s,counts["candidates"],counts["first_source_impossible"],counts["reverse_source_impossible"],counts["survivors"])
        rows.append(row)
        totals.update(counts)
        print(*row,flush=True)
    assert totals["candidates"]==82481
    print("TOTAL",dict(totals),flush=True)
    assert digest.hexdigest()=="ff00e70f24e0a8180271289c4b2efde6c8dd62e397291be4dab885fe93dbbefe"
    print("TRANSCRIPT_SHA256",digest.hexdigest(),flush=True)
    print("PASS: all 82481 physical support candidates are excluded.",flush=True)

if __name__=="__main__":
    main()

