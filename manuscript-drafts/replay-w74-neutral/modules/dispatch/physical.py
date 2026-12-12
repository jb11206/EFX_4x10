#!/usr/bin/env python3
"""Corroborate the written graph split on actual labelled goods. No source or price ledger is used as proof of an exclusion."""
from pathlib import Path as P
from itertools import combinations,combinations_with_replacement,permutations,product
from collections import Counter,defaultdict
from math import comb
import hashlib,json,sys
assert __debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode
D=P(__file__).resolve().parent;J=lambda p:json.loads(p.read_bytes());H=lambda b:hashlib.sha256(b).hexdigest();E=lambda j:(json.dumps(j,sort_keys=True,separators=(',',':'))+'\n').encode()
out=P(sys.argv[1]);assert len(sys.argv)==2 and out.is_absolute()and out.resolve()==out and out.parent.is_dir()and not out.exists()and not out.is_symlink()
catp=D.parent/'g137/graph-catalogue.json';assert H(catp.read_bytes())=='8440a4480b9eb7e0a71c1735c41d21d91ed552c4a1357b261ded3896ffeb6d34'
cat=J(catp);V=range(9);E2=list(combinations(V,2));C2=list(combinations(range(3),2))
def sig(edges):
 # Canonical labelled adjacency under every order preserving the graph's degree classes.
 e=set(tuple(sorted(v))for v in edges);a=[[int(tuple(sorted((i,j)))in e)for j in V]for i in V];classes=defaultdict(list)
 for i in V:classes[sum(a[i])].append(i)
 src=[tuple(permutations(classes[d]))for d in sorted(classes)];canon=None
 for q in product(*src):
  p=sum(q,());w=0
  for i,j in E2:w=(w<<1)|a[p[i]][p[j]]
  if canon is None or w<canon:canon=w
 return tuple(sorted(map(sum,a))),canon
cs={sig(z['edges']):i for i,z in enumerate(cat)};assert len(cs)==len(cat)==146
gg={};keys=set();m2={};m3=set();desc=Counter();hyp=Counter()
for code in range(8):
 for masks in combinations_with_replacement(range(8),6):
  if code.bit_count()+sum(m.bit_count()for m in masks)!=9:continue
  ed={e for i,e in enumerate(C2)if code>>i&1}|{(u,j+3)for j,m in enumerate(masks)for u in range(3)if m>>u&1}
  if any(all(x in e or y in e for e in ed)for x,y in E2):continue
  if not any({(x,y),(x,z),(y,z)}<=ed for x,y,z in combinations(V,3)):continue
  s=sig(ed);assert s in cs;graph=cs[s];sets=[set(x)for x in ed];nu=3 if any(not(a&b or a&c or b&c)for a,b,c in combinations(sets,3))else 2;assert nu==3 or any(a.isdisjoint(b)for a,b in combinations(sets,2));gg.setdefault(graph,nu);assert gg[graph]==nu;hyp[nu]+=1;desc[graph]+=1
  if nu==2:m2[(code,masks)]=(graph,ed)
  else:m3.add(graph)
assert set(gg)==set(range(146));assert sorted(set(gg)-m3)==[0,92,137,145]
perms=0;L=J(D/'label-transports.json');assert len(L)==len(m2)
for code,ms,g,p in L:
 graph,ed=m2.pop((code,tuple(ms)));assert graph==g and sorted(p)==list(V);assert {tuple(sorted([p[x],p[y]]))for x,y in ed}==set(map(tuple,cat[g]['edges']));p=[*p,9];mapped=[sum(1<<p[i]for i in range(10)if q>>i&1)for q in range(1024)]
 for q in range(1024):
  for i in range(10):
   if q>>i&1:assert mapped[q^(1<<i)]==(mapped[q]^(1<<p[i]));perms+=1
assert not m2 and perms==112640
inv=D.parent/'m3/inventory.json';assert H(inv.read_bytes())=='27d156bc45a2af67ee72a5e0e02725318deb13dbfb9efc6c86f8f36447c9b8a6';target=J(inv)['source_orbits'];named=set();paw=(3,9,10,17)
def eligible(x):
 return bool(x&7)if x.bit_count()==2 else not any((x&e)==e for e in paw)
def atom(q):return sum(1<<u for u in q)
for spare in V:
 a=set(V)-{spare}
 for r in (2,3,4):
  for labels in combinations(a,r):
   R=atom(labels);pool=R|(1<<spare)
   if any((pool&e)==e for e in paw) or(r==2 and not(pool&7)):continue
   rest=a-set(labels)
   for t in range(2,len(rest)-1):
    for T in combinations(rest,t):
     b=atom(T);c=atom(rest-set(T))
     if eligible(b)and eligible(c):named.add((R,b,c,512,spare))
orb=Counter(); actions=[]
for e in permutations(range(5,9)):
 p=(*range(5),*e,9);mp=tuple(sum(1<<p[i]for i in range(10)if x>>i&1)for x in range(1024));actions.append((p,mp))
for r,b,c,h,s in named:
 k=min((m[r],min(m[b],m[c]),max(m[b],m[c]),m[h],p[s])for p,m in actions);orb[k]+=1
assert sorted(orb)==[(*z['board'],z['spare'])for z in target] and len(named)==4900 and len(orb)==305

r=dict(marked_cover_descriptions=8*comb(13,6),qualified_by_matching=dict(hyp),classes_by_matching=dict(Counter(gg.values())),matching_two_multiplicity={k:desc[k]for k in sorted(gg)if gg[k]==2},labelled_deletion_permutation_identities=perms,matching_three_owner_labelled=len(named),matching_three_continuer_quotient=len(named)//2,matching_three_canonical=len(orb),matching_three_orbit_histogram=sorted(Counter(orb.values()).items()))
expected={'marked_cover_descriptions':13728,'qualified_by_matching':{2:22,3:954},'classes_by_matching':{2:4,3:142},'matching_two_multiplicity':{0:9,92:9,137:3,145:1},'labelled_deletion_permutation_identities':112640,'matching_three_owner_labelled':4900,'matching_three_continuer_quotient':2450,'matching_three_canonical':305,'matching_three_orbit_histogram':[[2,18],[8,107],[12,50],[24,118],[48,12]]}
assert E(r)==E(expected)
with out.open('xb')as f:f.write(E(r))
