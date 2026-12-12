"""Purely physical assertions and two exact coefficient identities; no external solver."""
from itertools import combinations as C, permutations
from collections import Counter
atoms=tuple(range(10));a,b,c,d=atoms[:4];h=9
O=frozenset(range(9));P=frozenset((a,c));Q=frozenset((b,d));off=O-P;U=off-Q;one=lambda x:frozenset((x,))
F,B,R,T=range(4);pay={B,R,T};rows=set(range(4));Hh=one(h);cnt=Counter()
def subs(s,k):return [frozenset(x) for x in C(sorted(s),k)]
def heads(s):return [s-{g} for g in s]
def safe(s):return s<=off and not Q<=s
def word(ass,full=False):
 assert set(ass)==rows
 V=set()
 for s in ass.values():assert V.isdisjoint(s);V.update(s)
 assert V<=set(atoms) and (not full or V==set(atoms))
def ordinary_faces(s):
 assert all(len(H)<=2 and (len(H)<2 or safe(H)) for H in heads(s))
def stock(i,S,j,Z):
 assert i!=j and safe(S) and safe(Z) and len(S)==len(Z)==3
 ordinary_faces(S);ordinary_faces(Z)
 for k in pay-{i,j}:
  t,=rows-{i,j,k}
  word({i:S,j:Z,k:P,t:Hh})
 assert pay-{i,j}
def vec(terms):
 return tuple(sum(sgn for s,sgn in terms if x in s) for x in atoms)
def equal(lhs,rhs):assert vec(lhs)==vec(rhs)
# Complete physical F/Q reserve for every non-F row and every plain triple.
for i in pay:
 for S in subs(U,3):
  for j in pay-{i}:
   t,=rows-{i,F,j}
   word({F:Q,i:S,j:P,t:Hh});ordinary_faces(S);cnt['plain stocks']+=1
# Exhaust possible width and pair incidences allowing all non-F nonpair widths.
physical=set()
for k in range(9):
 for m in range(2,9):
  n=8-k-m
  if n<2 or k<2 or (m==n==2):continue
  physical.add((k,*sorted((m,n))))
assert physical=={(2,2,4),(2,3,3),(3,2,3)}
for Dz in subs(O,3):
 if not P<=Dz:continue # a width-two physical veto can only be P
 for m in (2,3):
  for K in subs(O-Dz,m):
   L=O-Dz-K
   if len(K)==2 and K!=P:continue
   if len(L)==2 and L!=P:continue
   assert len(K)==len(L)==3
   if not K&Q or not L&Q:continue # directly excluded plain-triple stock
   for z in Dz:
    stock(B,K,R,L);cnt['width-two ordered witnesses']+=1
# Open all labelled K,W,omission, each eligible scalar switch, all physical final heads.
for K in subs(off,3):
 for W in subs(off-K,3):
  l,=off-K-W
  if not K&Q or not W&Q:continue
  assert safe(K) and safe(W) and l in U
  deck=W|{l}
  # Let z range over every physical position; old F room is deck-z.
  for z in deck:
   D=deck-{z}
   word({F:D,R:K,B:P,T:Hh})
   for transfer in [None]+list(K):
    if transfer is None:X,Y=W,K|{l}
    else:
     X,Y=(K-{transfer})|{l},W|{transfer}
     if not X&Q: # R genuinely funds X; such X is already excluded.
      assert X<=U;cnt['switches excluded by plain stock']+=1;continue
     assert transfer in U
    assert len(X)==3 and len(Y)==4 and safe(X) and safe(Y)
    assert W<=X or W<=Y
    ordinary_faces(X)
    for i in rows-{R}:
     for H in heads(Y):stock(R,X,i,H)
     for own,other in [(X,Y),(Y,X)]:
      for p in pay-{i,R}:
       t,=rows-{i,R,p}
       word({i:own,R:other,p:P,t:Hh},True);cnt['divider words']+=1
    if z==l:
     assert W==D;continue  # incompatible with cost_F(W)<m_F<=cost_F(D)
    equal([(D,1)],[(W,1),(one(z),-1),(one(l),1)])
    if transfer is None:
     equal([(K|{l},1),(K|{z},-1)],[(one(l),1),(one(z),-1)])
    else:
     # (X-(K+z)) = (D-Y), using actual physical bundles.
     equal([(X,1),(K|{z},-1)],[(D,1),(Y,-1)])
    if not safe(K|{z}):
     assert Q<=K|{z};cnt['z rejected by paid opposite pair']+=1;continue
    assert z in U and safe(D) and D&Q==W&Q
    word({F:D,R:K|{z},B:P,T:Hh},True)
    for i in (B,T):
     stock(i,K,R,W)
     for H in heads(K|{z}):
      if H==K:continue
      if not H&Q:assert H<=U;continue # true non-F veto would fund plain H
      g,=K-H;assert g in U
      V=D|{g}
      assert safe(H) and safe(V) and H|V==off and H.isdisjoint(V)
      for j in rows-{R}:
       for J in heads(V):stock(R,H,j,J)
      word({F:V,R:H,B:P,T:Hh},True)
      for p in pay-{i,R}:
       t,=rows-{i,R,p};word({R:V,i:H,p:P,t:Hh},True)
      J=(K|W)-H
      assert H<=K|W and safe(J)
      equal([(J,1)],[(K,1),(W,1),(H,-1)])
      stock(R,J,i,H);cnt['final labelled last-veto rows']+=1
g=((0,1),(0,2),(0,3),(1,2),(1,3))
def perm(m,v):
 return sum(1<<g.index(tuple(sorted((v[x],v[y])))) for n,(x,y) in enumerate(g) if m>>n&1)
orbit={tuple(perm(m,p) for m in q) for q in permutations((2,2,2,29)) for p in ((0,1,2,3),(1,0,2,3),(0,1,3,2),(1,0,3,2))}
assert len(orbit)==16
for k in sorted(cnt):print(k,cnt[k])
print('PASS: all retained cuts and veto words, exact vector cancellations, 1 canonical / 16 fixed-core labelled support books; hand proof, not an unrestricted price certificate.')
