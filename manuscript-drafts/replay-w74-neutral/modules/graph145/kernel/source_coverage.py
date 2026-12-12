#!/usr/bin/env python3
"""Independent physical source-set reconstruction for any graph145 row book.

Enumeration starts with the actual spare and nominee receipt, unlike the
pool-first discovery inventory.  No numerical search or solver is imported.
"""
from collections import Counter
from itertools import combinations,permutations
from pathlib import Path
import argparse,hashlib,json

I=frozenset(range(9))
EDGE_LIST=((0,1),(0,2),(0,7),(0,8),(1,2),(1,7),(1,8),(2,7),(2,8))
E=frozenset(frozenset(p) for p in EDGE_LIST)


def mask(s):return sum(1<<g for g in s)
def independent(s,edges):return not any(p<=s for p in edges)


def main():
    p=argparse.ArgumentParser();p.add_argument('inventory');p.add_argument('--report',required=True);args=p.parse_args()
    path=Path(args.inventory);inventory=json.loads(path.read_text());row=inventory['row0_book']
    assert inventory['graph']==145 and inventory['books'] is None
    A=frozenset(frozenset(edge) for e,edge in enumerate(EDGE_LIST) if row>>e&1);autos=[]
    for high in permutations((0,1,2)):
        for missing in permutations((7,8)):
            for isolates in permutations((3,4,5,6)):
                perm=dict(zip((0,1,2,7,8,3,4,5,6),high+missing+isolates))
                assert frozenset(frozenset(perm[g] for g in edge) for edge in E)==E
                if frozenset(frozenset(perm[g] for g in edge) for edge in A)==A:autos.append(perm)
    orbits=Counter();candidates=appends=0
    for spare in I:
        assigned=I-{spare}
        for rsize in (2,3,4):
            for rt in combinations(sorted(assigned),rsize):
                r=frozenset(rt);s=r|{spare}
                if not independent(s,A):continue
                rest=assigned-r
                for tsize in (2,3,4):
                    usize=len(rest)-tsize
                    if not 2<=usize<=4:continue
                    for tt in combinations(sorted(rest),tsize):
                        t=frozenset(tt);u=rest-t
                        if mask(t)>=mask(u):continue
                        if any(len(w)==2 and w not in E for w in (t,u)):continue
                        if any(len(w)>=3 and not independent(w,A) for w in (t,u)):continue
                        candidates+=1
                        if len(s)==3 and independent(s,E):appends+=1;continue
                        keys=[]
                        for perm in autos:
                            rr=mask(perm[x] for x in r)
                            tt,uu=sorted((mask(perm[x] for x in t),mask(perm[x] for x in u)))
                            keys.append((rr,tt,uu,perm[spare]))
                        orbits[min(keys)]+=1
    expected=Counter({tuple(entry['board'][:3])+(entry['spare'],):entry['physical_sources'] for entry in inventory['source_orbits']})
    assert candidates==inventory['physical_source_candidates'] and appends==inventory['direct_pair_cold_appends']
    assert sum(orbits.values())==inventory['remaining_physical_sources']
    assert len(autos)==inventory['automorphisms_fixing_row0_book'] and orbits==expected
    result={'status':'all actual physical source sets and orbit multiplicities independently matched',
            'row_book':row,'physical_source_candidates':candidates,'direct_pair_cold_appends':appends,
            'remaining_physical_sources':sum(orbits.values()),'orbits':len(orbits),'automorphisms':len(autos),
            'inventory_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'source coverage only; price-chart proof certificates remain separate'}
    Path(args.report).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':main()
