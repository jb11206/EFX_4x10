"""Pro087: exact-eleven two-active necessary support census, not a whole EFX proof.
Adapted from the cited exact-eight support enumerator; all count bounds are explicit.
No Lean is written or run.
"""
from collections import Counter,defaultdict
from itertools import combinations,permutations,product
from pathlib import Path
from argparse import ArgumentParser
import json
N=tuple(range(9)); E=tuple(combinations(N,2)); NE=36; ALL=(1<<9)-1
ei={a:1<<k for k,a in enumerate(E)}
physical=tuple(sum(1<<g for g in e)for e in E)
def bm(vals):return sum(1<<q for q in vals)
def bitset(m):
 while m:
  b=m&-m;m^=b;yield b.bit_length()-1
def key_edges(m):return tuple(E[q]for q in bitset(m))
def edge(p,q):return ei[tuple(sorted((p,q)))]
def mates(p,B):return sum(edge(p,q)for q in B)
def graph(p,q,D,S):return edge(p,q)|mates(p,S)|mates(p,D)|mates(q,D)
def allrows():
 seen=set()
 for p,q in permutations(N,2):
  L=tuple(g for g in N if g not in (p,q))
  for d in range(5):
   for D in combinations(L,d):
    T=tuple(g for g in L if g not in D)
    for s in range(min(len(T),9-2*d)+1):
     for S in combinations(T,s):seen.add(graph(p,q,D,S))
 return sorted(seen)
def bycount(R):
 out=defaultdict(list)
 for r in R:out[r.bit_count()].append(r)
 return out
def first_choices():
 for d in range(5):
  for s in range(min(7-d,9-2*d)+1):
   n=1+2*d+s
   if not 6<=n<=10:continue
   yield n,d,s,graph(0,1,tuple(range(2,2+d)),tuple(range(2+d,2+d+s)))
def adj(P):
 out=[0]*9
 for a,b in key_edges(P):
  out[a]|=1<<b;out[b]|=1<<a
 return out
def row_type(P):
 maxima=max(m.bit_count()for m in adj(P)); n=P.bit_count()
 d=n-maxima;s=2*maxima-n-1
 assert d>=0 and s>=0
 return n,d,s
def inv(a,b,c):return tuple((x.bit_count(),y.bit_count(),z.bit_count())for x,y,z in zip(adj(a),adj(b),adj(c)))
def code(P,order):
 f={q:k for k,q in enumerate(order)}
 return sum(edge(f[a],f[b])for a,b in key_edges(P))
def iso(A,B,swap=False):
 cases=[(A,B)]
 if swap:cases.append((B,A))
 out=[]
 for A,B in cases:
  X=defaultdict(list)
  for k,s in enumerate(inv(A,B,A&B)):X[s].append(k)
  # Sorting invariant signatures is a permitted canonical physical labelling.
  group=[X[s]for s in sorted(X)]
  if A==B:
   J=[tuple(sorted(g))for g in group] # full invariant classes are true twins for this sole book
   sig=code(A,sum(J,()))
   out.append((sig,sig));continue
  best=min((code(A,o), code(B,o))for P in product(*(permutations(g)for g in group)) for o in (sum(P,()),))
  out.append(best)
 return min(out)
def cap(P):
 C=key_edges(P)
 return next(k for k in range(1,5)if any(all(m&physical[ei[e].bit_length()-1]for e in C)for m in menus[k]))
def multibank(A,B):
 return any(not physical[a]&physical[b]for a in bitset(A)for b in bitset(B))
def repeat(A):return multibank(A,A)
menus={s:tuple(bm(e)for e in combinations(N,s))for s in range(1,9)}
inside={S:sum(ei[e]for e in E if physical[ei[e].bit_length()-1]&S==physical[ei[e].bit_length()-1])for S in range(512)}
def run():
 args=ArgumentParser()
 args.add_argument('--out',type=Path)
 cmd=args.parse_args()
 R=allrows(); B=bycount(R)
 assert len(R)==111207
 print('All distinct nonempty own-K4-free labelled threshold books, at most ten:',len(R),dict(sorted((i,len(j))for i,j in B.items())))
 S=set()
 for n,d,s,A in first_choices():
  assert row_type(A)==(n,d,s)
  for q in range(1,n+1):
   for E in B[q]:
    if (A|E).bit_count()!=11:continue
    if cap(A|E)!=3:continue
    C=row_type(E)
    # Allowed relabelling of the two genuinely active rows, with a deterministic first.
    if (n,d,s)<C:continue
    S.add(iso(A,E,swap=C==(n,d,s)))
 def fmt(m):return ','.join(''.join(map(str,e))for e in key_edges(m))
 cnt=Counter();out=[]
 for A,B in sorted(S):
  k=cap(A|B);r=int(repeat(A))+int(repeat(B)); c=multibank(A,B)
  assert any(all((A|B)&edge(x,y) for x,y in combinations(t,2)) for t in combinations(N,3))
  cnt[(k,r,c)]+=1
  out.append(dict(activeA=fmt(A),activeB=fmt(B),cover=k,repeat=r,distinct_banks=c))
 by_cover=Counter()
 for v in out:
  by_cover[v['cover']]+=1
 assert len(S)==3119 and cnt[(3,0,True)]==1 and cnt[(3,1,True)]==542 and cnt[(3,2,True)]==2576
 print('Canonical exact-eleven cover-three support pairs',len(S),'minimum physical cover',dict(sorted(by_cover.items())))
 for k in sorted(cnt,key=repr):print(k,cnt[k])
 if cmd.out:cmd.out.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':run()

