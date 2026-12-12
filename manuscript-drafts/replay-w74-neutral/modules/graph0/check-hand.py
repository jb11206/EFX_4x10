#!/usr/bin/env python3
"""Bind all local hand proofs, or run the supplementary original physical enumeration and compare its ten exact results. Neither mode reads private materials or proves a written theorem by a hash. Use through the assembled isolated reader."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import hashlib,json,os,stat,sys,tempfile
def need(x,msg):
 if not x:raise ValueError(msg)
need(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,"use python3 -IBS")
need(len(sys.argv)==3 and sys.argv[1] in ("bind","physical"),"MODE NEW-OUTPUT-FILE required")
base=Path(__file__).resolve().parent;dest=Path(sys.argv[2]);need(dest.is_absolute() and dest.resolve()==dest and dest.parent.is_dir() and not dest.exists() and not dest.is_symlink() and not dest.is_relative_to(base),"new external absolute output required")
h=lambda b:hashlib.sha256(b).hexdigest();enc=lambda j:(json.dumps(j,sort_keys=True,separators=(',',':'))+'\n').encode()
def f(path):
 need(stat.S_ISREG(path.lstat().st_mode),"not a regular file")
 with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW),"rb")as src:return src.read()
MANIFEST='51d8dd06258d5588a036c1dcd63e7b95d9641d4f30ac21b4985a560e0d94b07b'
m=f(base/"HAND-FILES.json");need(h(m)==MANIFEST,"unapproved hand package");j=json.loads(m);keys=set(j["hand_files"])|{"HAND-FILES.json","check-hand.py"}
actual=set()
for file in base.rglob("*"):
 mode=file.lstat().st_mode
 if stat.S_ISDIR(mode):continue
 need(stat.S_ISREG(mode),"special input");actual.add(str(file.relative_to(base)))
need(actual==keys,"incorrect source roster")
for name,(size,digest) in j["hand_files"].items():
 data=f(base/name);need(len(data)==size and h(data)==digest,"changed hand theorem: "+name)
result={"format":"local-nine-edge-hand-graph-v1","graph":0,"worksheet":74,"physical_enumeration_replayed":False,"whole_W74":False,"hand_manifest_sha256":h(m),"main_proof_sha256":j["hand_files"]["graph0/WHOLE-SIX-STAR-PROOF.md"][1],"hand_files_bound":len(j["hand_files"])}
def run():
 a,b,c,d=1,2,4,8;L=sum(1<<g for g in range(4,9));H=512;I=511;K=7;Tri={3,5,6};L0=16;J=L^L0;P=3;Q=d|L0;G=Tri|{a|d}|{d|e for e in [16,32,64,128,256]};n=Counter()
 def atoms(r):return [1<<i for i in range(10)if r>>i&1]
 def subs(r):return [z for z in range(r+1)if not z&~r]
 def heads(r):return [r^g for g in atoms(r)]
 def stock(rx,budg):
  assert len(rx)==4 and all(rx) and all(not x&y for x,y in combinations(rx,2))and H in rx
  for i in range(4):
   for j,y in enumerate(rx):
    if i==j:continue
    for z in heads(y):
     assert budg(i,z),(i,j,z,rx)
     n['literal_head_comparisons_in_conditional_stocks']+=1
  n['all_funded_physical_stocks_or_replacements']+=1
 for t,e in product(Tri,atoms(L)):
  g1,g2=atoms(t);assert any(({k|d,l|e}&G)==set()for k,l in [(g1,g2),(g2,g1)])
  n['original_disjoint_author_uncrossings']+=1
 def edge_masks(mask):return {x for j,x in enumerate((3,5,6))if mask>>j&1}
 for k1,k2 in product(range(1,8),repeat=2):
  A,B=edge_masks(k1),edge_masks(k2)
  if A|B!=Tri:continue
  for m in atoms(K):
   # m can be greatest only if replacing a paid edge endpoint by m does not make it an unpaid edge.
   if any(k not in A for t0 in A for v in atoms(t0)for k in [(t0^v)|m]if m&t0==0):continue
   for x in atoms(K):
    if any(k not in B for t0 in B for v in atoms(t0)for k in [(t0^v)|x]if x&t0==0):continue
    n['possible_triangle_books_and_greatest_atoms']+=1
    if 6 in A&B or ((K^m)in B and (K^x)in A):continue
    if 6 not in A:AA,BB=B,A;m0=x
    else:AA,BB=A,B;m0=m
    assert AA==Tri
    assert(m0==a and bool(BB&{3,5}))or(m0==b and BB=={3})or(m0==c and BB=={5})
 for C,D0 in product(subs(L),repeat=2):
  if not C or not D0 or C|D0!=L or not C&L0:continue
  shared=bool(C&D0)
  if shared and not D0&L0:continue # choose an actual shared fixed mate; every choice is reached by the same five-leaf relabelling
  n['two_private_books_with_named_fixed_mate']+=1
  def small(z):return z.bit_count()<=1 or (z.bit_count()==2 and z not in G)
  def cold(i,z):
   if small(z):return True
   if z&~(c|J)==0:return True # (5)
   if not shared and z&~(c|L)==0 and (z&L).bit_count()<=4:return True # (7)
   if i in (2,3)and z&~(b|c|J)==0:return True # (8)
   if i in(2,3)and z in Tri:return True
   return False
  genuine=(C,D0)
  for R in combinations(atoms(J if shared else L),2):
   r=sum(R);H0=a|r
   for i in (1,2,3):
    issuer=H0
    if i==1:
     z=next((x for x in atoms(C|D0)if not x&r),None);assert z is not None
     hBank=2 if z&C else 3;bare=5-hBank
    else:
     hBank=5-i;bare=1;their=genuine[hBank-2];ours=genuine[i-2]
     off=atoms(their&~r)
     if off:z=off[0]
     else:
      assert not shared and their&~r==0;z=atoms(their)[0];out=atoms(ours&~r)[0];assert out&ours and not z&ours
      issuer=(issuer^z)|out
    q=[6,0,0,0];q[i]=issuer;q[hBank]=d|z;q[bare]=H
    stock(q,lambda ii,head:small(head));n['one_a_triple_caps_under_hypothetical_funding']+=1
  def cap9(i,z):
   allow=J if shared else L
   return i in(1,2,3)and z&~(a|allow)==0 and(z&L).bit_count()<=2 and z&a
  for native in (a,b):
   for S in subs(J):
    X=(a|S)if native==a else b|(J^S);Y=(b|c|(J^S))if native==a else(a|c|S)
    assert X&Y==0 and X|Y|Q==I and not Q&(X|Y)
    if native==b and S.bit_count()>=3:
     assert X.bit_count()<=2 and X not in G and any((q&(a|c))==(a|c)for q in heads(Y));continue
    for head in heads(X if native==a else Y):
     for i in(2,3):
      if cold(i,head)or cap9(i,head):continue
      if native==a:
       assert S==J and head&a and(head&L).bit_count()==3
       r=head&L;other=5-i;their=genuine[other-2];ours=genuine[i-2];mats=atoms(their&~r)
       if mats:z=mats[0];issuer=head
       else:
        assert not shared;z=atoms(their)[0];out=atoms(ours&~r)[0];assert not z&ours;issuer=(head^z)|out
       q=[6,H,0,0];q[i]=issuer;q[other]=d|z
       def bill(ii,z):
        if cold(ii,z)or cap9(ii,z):return True
        if ii==0 and z&a and not z&~(a|L) and(z&L).bit_count()<=2:
         # (10) buys a plus the 3 greatest J leaves. In a split book the fixed mate is A's actual smallest L singleton; the two best of all L fit.
         assert not shared or not(z&L0);return True
        return False
       stock(q,bill);n['native_a_quartet_head_exits']+=1
      else:
       assert S.bit_count()==2 and head&(a|c)==a|c and(head&L).bit_count()==1
       r=head&L;other=5-i;ours=genuine[i-2]
       if not shared and ours&~r:
        p=atoms(ours&~r)[0];assert (d|p)in G and (d|c)not in G and cap9(i,(head^c)|p);n['native_b_singly_sponsored_replacements']+=1;continue
       if not shared:assert i==3 and ours==r and C&L0
       q=[X,H,0,0];q[i]=head;q[other]=Q
       assert X.bit_count()==3 # A is the true owner of X in this auxiliary stock, independently of B's choice in the eight-good cut.
       stock(q,lambda ii,z:cold(ii,z)or(z==a|c and ii in (0,1)));n['native_b_ac_head_exits']+=1
    for picked in (X,Y):
     rooms=(Y if picked==X else X,picked,Q,H);assert sum(rooms)==1023 and all(not p&q for p,q in combinations(rooms,2));n['complete_original_labelled_chooser_allocations_under_proved_guards']+=1
 assert all(v>0 for v in n.values())

 return n
EXPECTED={'all_funded_physical_stocks_or_replacements': 4632, 'complete_original_labelled_chooser_allocations_under_proved_guards': 5184, 'literal_head_comparisons_in_conditional_stocks': 119340, 'native_a_quartet_head_exits': 768, 'native_b_ac_head_exits': 1956, 'native_b_singly_sponsored_replacements': 348, 'one_a_triple_caps_under_hypothetical_funding': 1908, 'original_disjoint_author_uncrossings': 15, 'possible_triangle_books_and_greatest_atoms': 81, 'two_private_books_with_named_fixed_mate': 96}
if sys.argv[1]=="physical":
 n=run()
 need(enc(n)==enc(EXPECTED),"physical counts differ")
 result.update(physical_enumeration_replayed=True,checks=dict(n))
with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False)as f0:
 f0.write(enc(result));f0.flush();os.fsync(f0.fileno());name=f0.name
try:os.link(name,dest)
finally:os.unlink(name)
