#!/usr/bin/env python3
"""Independent original-price admission of the derived private-spoke nominee.

The established independent required-book auditor supplies the full generic
source/stock/literal-map checks.  This file separately reconstructs the nine
additional, analytically derived nomination clauses.  No generator is read.
"""
import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
from local_clique import approved
import audit_required_source_atlases as required
import source_minimal_gift_clause as minimum_gift

NOMINATION='actual 27 sponsor with a second distinct paid pair; derived global native 2'
original_premises=required.premise_strings
USE_FIRST_CLIQUE=False
USE_MINIMAL_GIFT=False
MINIMUM_GIFT_SHA='a7e334df0d19e6892b66842cd80c71c4f66059461faee3aff76f179b8c386b89'

def nominated_premises(graph,books,rowbook,source,*args,**kwargs):
    assert graph['id']==137 and books is None and rowbook==128
    result=original_premises(graph,books,rowbook,source,*args,**kwargs)
    result.extend(f'(> {required.sym(0,2)} {required.sym(0,g)})' for g in range(9) if g!=2)
    alternatives=[]
    for endpoints in graph['edges']:
        if set(endpoints)=={2,7}:continue
        pair=sum(1<<g for g in endpoints)
        alternatives.append(required.rel('>=',0,pair,0,512))
    assert len(alternatives)==8
    result.append(required.either(alternatives))
    if USE_FIRST_CLIQUE:
        second_candidates={g for edge in graph['edges'] if 2 in edge for g in edge if g!=2}
        assert second_candidates=={0,1,5,6,7,8}
        branches=[]
        for second in sorted(second_candidates):
            outside=sorted(set(range(9))-{2,second})
            branches.append(required.both(required.rel('>=',0,source[0],0,(1<<a)|(1<<b))
                                           for a,b in combinations(outside,2)))
        result.append(required.either(branches))
    if USE_MINIMAL_GIFT:
        used=0
        for room in source:used|=room
        free=1023^used
        assert free.bit_count()==1 and free<512
        spare=free.bit_length()-1
        result.extend([minimum_gift.issuer_room_clause(source,spare),
                       minimum_gift.minimal_gift_clause(source,spare)])
    return result

required.premise_strings=nominated_premises

def audit(prefix,inventory):
    global USE_FIRST_CLIQUE,USE_MINIMAL_GIFT
    prefix=Path(prefix);meta=json.loads(prefix.with_suffix('.status.json').read_text())
    inv=json.loads(Path(inventory).read_text())
    assert meta['graph']==inv['graph']==137 and meta['row0_book']==inv['row0_book']==128
    assert meta['books'] is inv['books'] is None
    assert meta['row0_required'] is inv['row0_required'] is True
    assert meta['nomination_gate']==NOMINATION and meta['strict_source'] is True
    assert meta['allow_other_pair_ties'] is True
    assert not any(meta.get(k) for k in ('pair_floor','pure_pairs','lex_peer','max_row_size','pareto_exits',
                                       'proved_large_book_bound','large_book_theorem_bound'))
    if any(record['kind']=='terminal_pareto' for record in json.loads(prefix.with_suffix('.cuts.json').read_text())):
        assert meta.get('terminal_pareto_cuts') is True and meta.get('terminal_source') is True
    USE_FIRST_CLIQUE=meta.get('first_clique_cash',False)
    assert type(USE_FIRST_CLIQUE) is bool
    if USE_FIRST_CLIQUE:
        assert approved(meta) is True
    USE_MINIMAL_GIFT=meta.get('minimal_gift_source',False)
    assert type(USE_MINIMAL_GIFT) is bool
    if USE_MINIMAL_GIFT:
        assert meta['minimal_gift_reconstructor_sha256']==MINIMUM_GIFT_SHA
        assert hashlib.sha256(Path(minimum_gift.__file__).read_bytes()).hexdigest()==MINIMUM_GIFT_SHA
    result=required.audit(prefix,inventory)
    result['nomination_gate']=NOMINATION
    result['first_clique_cash']=USE_FIRST_CLIQUE
    result['minimal_gift_source']=USE_MINIMAL_GIFT
    result['private_auditor_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['required_auditor_sha256']=hashlib.sha256(Path(required.__file__).read_bytes()).hexdigest()
    return result

def main():
    parser=argparse.ArgumentParser();parser.add_argument('prefix');parser.add_argument('--inventory',required=True)
    parser.add_argument('--output');args=parser.parse_args();result=audit(args.prefix,args.inventory)
    text=json.dumps(result,indent=2)+'\n'
    if args.output:Path(args.output).write_text(text)
    print(text,end='')

if __name__=='__main__':main()
