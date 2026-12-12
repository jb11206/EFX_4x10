#!/usr/bin/env python3
"""Independent standard-library replay. Price discovery scripts are not imported."""
from itertools import combinations as choose, permutations
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")

W = Path(__file__).resolve().parent
import importlib.util
spec=importlib.util.spec_from_file_location('physical', W/'star-failed-physical.py')
geo=importlib.util.module_from_spec(spec);spec.loader.exec_module(geo)
M='NSW'
CNS={0:9514}
def read_lrat(path):
    steps=[]
    with gzip.open(path,'rt') as f:
        for line in f:
            bits=line.split()
            if bits[1]=='d':continue
            j,*rest=map(int,bits)
            cut=rest.index(0)
            assert rest[-1]==0
            steps.append((j,rest[:cut],rest[cut+1:-1]))
    return steps

def ordered(a):
    s = set(a)
    assert 0 not in s and not any(-l in s for l in s)
    return tuple(sorted(s))


def contradiction(atoms, lits, ws):
    assert lits and len(lits) == len(ws) and all(type(w) is int and w > 0 for w in ws)
    assert all(0 < abs(l) <= len(atoms) for l in lits) and any(l < 0 for l in lits)
    assert all(sum((1 if l > 0 else -1) * w * atoms[abs(l)-1][j]
                   for l, w in zip(lits, ws)) == 0 for j in range(40))


def rup(clauses, goal, hints, j, atom_count):
    assert hints and all(0 < q < j and q in clauses for q in hints)
    values = set(-l for l in goal)
    assert all(0 < abs(l) <= atom_count for l in values) and len(values) == len(goal)
    assert not any(-l in values for l in values)
    for ix, idx in enumerate(hints):
        c = clauses[idx]
        assert not any(l in values for l in c)
        left = [l for l in c if -l not in values]
        if not left:
            assert ix == len(hints)-1
            return
        assert len(left) == 1
        values.add(left[0])
    raise AssertionError("no contradiction")


def test(k, cert, expanded=False):
    atoms = [tuple(a) for a in cert["atoms"]]
    assert len(set(atoms)) == len(atoms)
    assert all(len(a) == 40 and any(a) and all(type(b) is int for b in a) for a in atoms)
    idx = {a: i for i, a in enumerate(atoms, 1)}
    chosen = set(cert["selected"]) if not expanded else None
    def encode(a, positive):
        if not any(a):return positive
        i = idx.get(a)
        return (i if positive else -i) if i is not None else None
    raw = {}
    count = 0
    ledger=[]
    for j, c in enumerate(geo.catalogue(k,encode,M,ledger), 1):
        count = j
        if chosen is None or j in chosen:
            assert None not in c, j
            assert not any(l is True for l in c)
            raw[j] = ordered(l for l in c if l is not False)
    assert count == CNS.get(k,count) and (chosen is None or set(raw) == chosen)
    clauses = raw.copy()
    for j, ls, ws in cert["bills"]:
        assert j > count and j not in clauses
        contradiction(atoms, ls, ws)
        clauses[j] = ordered(-l for l in ls)
    for j, c, hints in cert["rup"]:
        assert j not in clauses and tuple(c) == ordered(c)
        rup(clauses, c, hints, j, len(atoms))
        clauses[j] = c
    assert cert["rup"][-1][1] == []
    print(f"original Pro6 star 0035 failed cut card {k}: {len(raw)} physical clauses, {len(cert['bills'])} "
          f"exact integer bills, {len(cert['rup'])} positive RUP; contradiction", flush=True)
    return clauses, count, ledger


def compact(k):
    P=W/f'star-failed-{k}-{M}'
    with gzip.open(P.with_name(P.name+'-untrimmed.json.gz'),'rt') as f:
        src=json.load(f)
    d=src['raw_count']
    bills=[(d+j,c,ws) for j,(c,ws) in enumerate(src['certificates'],1)]
    rules=[(j,sorted(c),h) for j,c,h in read_lrat(P.with_name(P.name+'-untrimmed.lrat.gz'))]
    cert=dict(atoms=src['atoms'],bills=bills,rup=rules)
    clauses,d,ledger=test(k,cert,True)
    deps={j:h for j,c,h in rules}
    seen,todo=set(),[rules[-1][0]]
    while todo:
        j=todo.pop()
        if j in seen:continue
        seen.add(j);todo.extend(deps.get(j,()))
    picked=sorted(j for j in seen if j<=d)
    old=sorted({abs(l) for j in seen for l in clauses[j]})
    idx={a:j for j,a in enumerate(old,1)}
    def ren(l):return idx[l] if l>0 else -idx[-l]
    output=dict(atoms=[cert['atoms'][j-1] for j in old],selected=picked,
                bills=[(j,[ren(l) for l in c],ws) for j,c,ws in bills if j in seen],
                rup=[(j,sorted(ren(l) for l in c),h) for j,c,h in rules if j in seen])
    with gzip.open(W/f'star-failed-{k}-certificate.json.gz','wt') as f:
        json.dump(output,f,separators=(',',':'))
    test(k,output)
    from collections import Counter
    print(Counter(ledger[j-1][0] for j in picked))
    for j in picked:
        kind,board=ledger[j-1]
        if board:print(j,kind,board)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--compact':
        for k in map(int,sys.argv[2:]):compact(k)
    else:
        for k in range(1):
            with gzip.open(W/f'star-failed-{k}-certificate.json.gz','rt') as f:
                test(k,json.load(f))
