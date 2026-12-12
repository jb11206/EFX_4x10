#!/usr/bin/env python3
"""Independent owner-word enumeration of fixed/universal physical sources.

No source-inventory helper, solver, price sample, or Lean is imported.
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import argparse,hashlib,json

CATALOGUE=json.loads((Path(__file__).resolve().parents[1]/'graph-catalogue.json').read_text())
PAIRSETS={frozenset(p) for p in combinations(range(9),2)}
SUBSETS=[frozenset(g for g in range(9) if s>>g&1) for s in range(512)]

def mask(s):return sum(1<<g for g in s)

def group(edges,books):
    graph=set(edges);paid=[{e for j,e in enumerate(edges) if b>>j&1} for b in books]
    classes=defaultdict(list)
    for g in range(9):classes[(sum(g in e for e in graph),*(sum(g in e for e in p) for p in paid))].append(g)
    classes=list(classes.values());result=[]
    for choices in product(*(permutations(c) for c in classes)):
        p=list(range(9))
        for c,d in zip(classes,choices):
            for x,y in zip(c,d):p[x]=y
        def image(e):return frozenset(p[g] for g in e)
        if {image(e) for e in graph}!=graph:continue
        if any({image(e) for e in es}!=es for es in paid):continue
        result.append(p)
    return result

def caps(edges,books):
    paid=[{e for j,e in enumerate(edges) if b>>j&1} for b in books]
    cold=[set() for _ in range(4)]
    for i in range(4):
        cold[i]|={s for s in SUBSETS if len(s)<2}
        cold[i]|=PAIRSETS-paid[i]
    def reserve(issuer,excluded):
        for i,j in permutations([r for r in range(4) if r!=issuer],2):
            for p in paid[i]:
                if p&excluded:continue
                for q in paid[j]:
                    if not q&(excluded|p):return True
        return False
    for size in (3,4,5):
        for s in SUBSETS:
            if len(s)!=size:continue
            if not all(s-{g} in cold[i] for i in range(4) for g in s):continue
            for issuer in range(4):
                if reserve(issuer,s):cold[issuer].add(s)
    robust=[]
    for h in combinations(range(9),4):
        h=frozenset(h)
        if all(reserve(i,frozenset(range(9))-h) for i in range(4)):robust.append(h)
    return paid,cold,robust

def verify(filename):
    filename=Path(filename)
    saved=json.loads(filename.read_text());books=saved['books']
    edges=[frozenset(e) for e in CATALOGUE[saved['graph']]['edges']]
    nominated=saved['row0_book'] if books is None else books[0]
    nominated_paid={e for j,e in enumerate(edges) if nominated>>j&1}
    perms=group(edges,[nominated] if books is None else books)
    if books is not None:paid,cold,robust=caps(edges,books)
    raw=set()
    for bare in ([3] if books is None else [1,2,3]):
        owners=[i for i in range(4) if i!=bare]
        for word in product(range(4),repeat=9):
            if word.count(3)!=1:continue
            rooms=[frozenset(g for g,o in enumerate(word) if o==j) for j in range(3)]
            if any(len(s)<2 for s in rooms):continue
            spare=word.index(3);board=[frozenset() for _ in range(4)]
            for i,s in zip(owners,rooms):board[i]=s
            r=board[0];pool=r|{spare};continuers=[i for i in owners if i!=0]
            if any(e<=pool for e in nominated_paid):continue
            if any(len(board[i])>=3 and any(e<=board[i] for e in nominated_paid) for i in continuers):continue
            if len(pool)==3 and not any(e<=pool for e in edges):continue
            if any(len(board[i])==2 and board[i] not in edges for i in continuers):continue
            if books is not None:
                if any(len(board[i])>=3 and any(e<=board[i] for e in paid[bare]) for i in owners):continue
                if any(len(board[i])==2 and board[i] not in paid[i] for i in continuers):continue
                if any(len(board[i])>=3 and board[i] in cold[i] for i in continuers):continue
                if any(not r&h for h in robust):continue
            encoded=[mask(s) for s in board];encoded[bare]=512
            if books is None:encoded[1:3]=sorted(encoded[1:3])
            raw.add((*encoded,spare))
    canonical=set()
    for entry in raw:
        orbit=[]
        for p in perms:
            encoded=[512 if m==512 else mask(p[g] for g in SUBSETS[m]) for m in entry[:4]]
            if books is None:encoded[1:3]=sorted(encoded[1:3])
            orbit.append((*encoded,p[entry[4]]))
        canonical.add(min(orbit))
    expected={(*r['board'],r['spare']) for r in saved['source_orbits']}
    assert canonical==expected,(filename,sorted(canonical-expected),sorted(expected-canonical))
    assert len(perms)==saved['automorphism_count']
    key='physical_sources_up_to_continuing_swap' if books is None else 'physical_sources'
    assert len(raw)==saved[key]
    return {'inventory':str(filename),'graph':saved['graph'],'physical_sources':len(raw),'automorphisms':len(perms),
            'orbits':len(canonical),'sha256':hashlib.sha256(filename.read_bytes()).hexdigest()}

