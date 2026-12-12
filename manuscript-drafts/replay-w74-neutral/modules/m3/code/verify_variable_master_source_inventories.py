#!/usr/bin/env python3
"""Independent physical owner-word coverage for the two variable-union masters.

No discovery inventory helper, valuation model, solver, or old census stream
is imported. Every assignment of the nine real ordinary goods is considered.
Physical automorphisms are regenerated from invariant degree classes.
"""
from collections import defaultdict
from itertools import combinations,permutations,product
from pathlib import Path
import hashlib,json

SUBSETS=[frozenset(g for g in range(9) if mask>>g&1) for mask in range(512)]

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def mask(goods):return sum(1<<g for g in goods)

def group(candidates,required,native):
 classes=defaultdict(list)
 for g in range(9):classes[(sum(g in e for e in candidates),sum(g in e for e in required),g==native)].append(g)
 classes=list(classes.values());result=[]
 for choices in product(*(permutations(c) for c in classes)):
  p=list(range(9))
  for origins,images in zip(classes,choices):
   for old,new in zip(origins,images):p[old]=new
  def image(edge):return frozenset(p[g] for g in edge)
  if {image(e) for e in candidates}!=candidates or {image(e) for e in required}!=required:continue
  if native is not None and p[native]!=native:continue
  result.append(tuple(p))
 return result

def verify(path,candidates,required,native,expected):
 path=Path(path);saved=json.loads(path.read_text());sources=saved['source_orbits']
 raw=set()
 for word in product(range(4),repeat=9):
  if word.count(3)!=1:continue
  rooms=[frozenset(g for g in range(9) if word[g]==i) for i in range(3)]
  if any(not 2<=len(room)<=4 for room in rooms):continue
  free=word.index(3);pool=rooms[0]|{free}
  if any(e<=pool for e in required):continue
  if any(len(rooms[i])>=3 and any(e<=rooms[i] for e in required) for i in (1,2)):continue
  if any(len(rooms[i])==2 and rooms[i] not in candidates for i in (1,2)):continue
  if len(pool)==3 and not pool&{0,1,2}:continue
  raw.add(tuple(mask(room) for room in rooms)+(512,free))
 maps=group(candidates,required,native)
 assert len(maps)==expected['automorphisms']
 covered=set();representatives=[];orbit_sizes=[]
 for source in sources:
  assert set(source)=={'board','spare'}
  representative=tuple(source['board'])+(source['spare'],)
  assert representative in raw
  room_sets=[SUBSETS[m] for m in representative[:3]];orbit=set()
  for p in maps:
   board=[mask(p[g] for g in room) for room in room_sets];spare=p[representative[4]]
   orbit.add((*board,512,spare));orbit.add((board[0],board[2],board[1],512,spare))
  assert representative==min(orbit),('noncanonical saved source',representative,min(orbit))
  assert not covered&orbit,'Repeated canonical physical source orbit'
  covered.update(orbit);representatives.append(representative);orbit_sizes.append(len(orbit))
 assert covered==raw,('physical owner-word coverage mismatch',len(raw-covered),len(covered-raw))
 assert representatives==sorted(set(representatives))
 up_to_swap={(a,min(b,c),max(b,c),h,g) for a,b,c,h,g in raw}
 assert len(raw)==2*len(up_to_swap)
 assert len(sources)==expected['orbits']
 if 'physical_sources_up_to_continuing_swap' in saved:
  assert len(up_to_swap)==saved['physical_sources_up_to_continuing_swap']
 if 'automorphism_count' in saved:assert len(maps)==saved['automorphism_count']
 return {'inventory':str(path),'sha256':sha(path),'full_named_continuer_sources':len(raw),
         'physical_sources_up_to_continuing_swap':len(up_to_swap),'physical_automorphisms':len(maps),
         'source_orbits':len(sources),'all_orbits_pairwise_disjoint_and_exact':True,
         'complete_owner_word_set_matched':True,'orbit_sizes':orbit_sizes}

