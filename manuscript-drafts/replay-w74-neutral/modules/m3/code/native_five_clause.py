#!/usr/bin/env python3
"""Independent physical reconstruction of a native-five structural clause.

Imports no discovery, source-inventory, price solver, numerical library or
proof kernel. The underlying count-free theorem is SUBSET-NATIVE-FIVE-
RESERVES.md Sections1--2. A structural clause has no allocation-map heads;
its proof retains every literal head through the global minimum argument.
"""
from itertools import combinations

def labels(mask):return [g for g in range(9) if mask&(1<<g)]
def physical_mask(mask):return type(mask) is int and 0<=mask<512

def native_five_conditions(record):
    assert record['kind']=='subset_native_five'
    core=record['core'];native=record['native_set']
    assert physical_mask(core) and core.bit_count()==5
    assert physical_mask(native) and native and native&core==native
    best=record['best_in_set'];reserves=record['reserves'];completing=record['completion_row']
    assert len(best)==len(reserves)==4
    assert all(type(g) is int and 0<=g<9 and native&(1<<g) for g in best)
    assert type(completing) is int and 0<=completing<4
    conditions=[]
    for issuer in range(4):
        b=best[issuer]
        for g in labels(native):
            if g!=b:conditions.append(('native_rank',issuer,1<<b,1<<g))
        reserve=reserves[issuer];pairs=reserve['pairs'];owners=reserve['owners']
        assert len(pairs)==len(owners)==2
        assert all(physical_mask(pair) and pair.bit_count()==2 for pair in pairs)
        assert not pairs[0]&pairs[1] and pairs[0]|pairs[1]==core^(1<<b)
        assert all(type(i) is int and 0<=i<4 and i!=issuer for i in owners)
        assert owners[0]!=owners[1]
        conditions.extend(('actual_funding',owner,pair,512) for owner,pair in zip(owners,pairs))
    for g in labels(core):
        if g!=best[completing]:conditions.append(('completing_native',completing,1<<best[completing],1<<g))
    return conditions

def native_five_cut_string(record,source=None):
    """Return the full denial clause and0 literal-map guards.

    This is a proved structural theorem premise, not a stored allocation.
    `source` is accepted only for compatibility with physical-map callbacks.
    """
    conditions=native_five_conditions(record)
    def price(row,mask):
        terms=[f'v{row}_{g}' for g in range(10) if mask&(1<<g)]
        return terms[0] if len(terms)==1 else '(+ '+' '.join(terms)+')'
    formulas=[f'(>= {price(row,left)} {price(row,right)})' for _,row,left,right in conditions]
    return '(not (and '+' '.join(formulas)+'))',0
