#!/usr/bin/env python3
"""Literal necessary clauses from the proved minimum rejecting source gift.

This is a physical reconstruction gate, with no price model, solver, source
search or hypothetical room funding. See MINIMAL-GIFT-SOURCE-CLAUSE.md.
"""

def atoms(mask):return [g for g in range(10) if mask>>g&1]
def value(row,mask):
    terms=[f'v{row}_{g}' for g in atoms(mask)]
    return '0' if not terms else terms[0] if len(terms)==1 else '(+ '+' '.join(terms)+')'
def relation(op,row,left,right):return f'({op} {value(row,left)} {value(row,right)})'
def together(items):return '(and '+' '.join(items)+')'


def physical_source(source,spare):
    assert len(source)==4 and source[3]==512
    assert type(spare) is int and 0<=spare<9
    used=0
    for room in source:
        assert type(room) is int and 0<room<1024 and not used&room
        used|=room
    assert used==1023^(1<<spare)
    assert all(2<=room.bit_count()<=4 and room<512 for room in source[:3])


def issuer_room_clause(source,spare):
    physical_source(source,spare)
    branches=[together([relation('<=',0,source[j],source[0]),
                        relation('<',3,source[j],512)]) for j in (1,2)]
    return '(or '+' '.join(branches)+')'


def minimal_gift_clause(source,spare):
    physical_source(source,spare)
    free=1<<spare;pool=source[0]|free;branches=[]
    # Enumerate literal subsets of the actual pool, including every possible
    # global minimum rejecting gift. A gift avoiding the spare must equal R.
    for gift in range(1,512):
        if gift&pool!=gift or gift==pool or gift.bit_count()<2:continue
        if not gift&free and gift!=source[0]:continue
        heads=[relation('>=',i,source[i],gift^(1<<g))
               for i in range(4) for g in atoms(gift)]
        heads.extend([relation('<=',0,gift,source[0]),relation('<=',3,gift,512)])
        issuers=[]
        for j in (1,2):
            issuers.append(together([relation('>',j,gift,source[j]),
                                     relation('<=',0,source[j],source[0]),
                                     relation('<',3,source[j],512)]))
        heads.append('(or '+' '.join(issuers)+')')
        branches.append(together(heads))
    assert len(branches)=={2:3,3:7,4:15}[source[0].bit_count()]
    return '(or '+' '.join(branches)+')'
