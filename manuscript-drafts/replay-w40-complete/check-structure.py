"""Exact, standard-library cross-check of the ten shapes in Pro prompt 40.

The written proof supplies exhaustiveness. This independently checks its
parameter-to-census labels, pair counts, triangles, matchings and covers.
It does not infer a price witness from a graph or execute any Lean.
"""
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import sys

EXPECTED = {
    'G05': '03 04 13 14 23 24',
    'G17': '04 15 24 25 34 35',
    'G20': '05 15 23 24 35 45',
    'G37': '04 16 26 36 45 56',
    'G38': '05 15 26 36 45 46',
    'G39': '05 15 26 36 46 56',
    'G40': '05 16 26 36 46 56',
    'G50': '01 27 37 47 57 67',
    'G53': '02 12 37 47 57 67',
    'G56': '03 13 23 47 57 67',
}

def parse(words):
    return frozenset(tuple(sorted(map(int, word))) for word in words.split())

def vertices(edges):
    return sorted(set().union(*(set(e) for e in edges)))

def canonical(edges):
    vs = vertices(edges)
    degree = {v: sum(v in e for e in edges) for v in vs}
    groups = [tuple(v for v in vs if degree[v] == d) for d in sorted(set(degree.values()))]
    answers = []
    for blocks in product(*(permutations(g) for g in groups)):
        order = tuple(v for block in blocks for v in block)
        rename = {v: i for i, v in enumerate(order)}
        answers.append(tuple(sorted(tuple(sorted(rename[v] for v in e)) for e in edges)))
    return min(answers)

def matching_number(edges):
    return max(k for k in range(len(edges) + 1)
               if any(len(set().union(*(set(e) for e in part))) == 2*k
                      for part in combinations(edges, k)))

def cover_number(edges):
    return min(k for k in range(len(vertices(edges)) + 1)
               if any(all(set(e) & set(part) for e in edges)
                      for part in combinations(vertices(edges), k)))

def triangle_free(edges):
    return not any(all(tuple(sorted(e)) in edges for e in combinations(triple, 2))
                   for triple in combinations(vertices(edges), 3))

def model(a, b, c, adjacent):
    edges = {(0, 1)} if adjacent else set()
    at = 2
    for _ in range(a):
        edges.add((0, at)); at += 1
    for _ in range(b):
        edges.add((1, at)); at += 1
    for _ in range(c):
        edges.update(((0, at), (1, at))); at += 1
    return frozenset(edges)

actual = {tag: parse(keys) for tag, keys in EXPECTED.items()}
names = {canonical(edges): tag for tag, edges in actual.items()}
assert len(names) == 10
parameter_rows = []
for c in range(4):
    for a in range(7):
        b = 6 - 2*c - a
        if a > b or a + c <= 0 or b + c <= 0:
            continue
        parameter_rows.append(((a, b, c, 0), model(a, b, c, False)))
for a in (1, 2):
    b = 5 - a
    parameter_rows.append(((a, b, 0, 1), model(a, b, 0, True)))
assert len(parameter_rows) == 11
assert {canonical(edges) for _, edges in parameter_rows} == set(names)
for parameters, edges in parameter_rows:
    assert len(edges) == 6 and triangle_free(edges)
    assert matching_number(edges) == cover_number(edges) == 2
    print('PARAMETER', parameters, names[canonical(edges)])

default = Path(__file__).resolve().parent / '../../../analytical-continuation/funded-pair-6-covered/census.audit'
ledger = Path(sys.argv[1]) if len(sys.argv) > 1 else default
data = ledger.read_bytes()
rows = {}
for line in data.decode().splitlines():
    fields = line.split()
    if fields and len(fields[0]) == 3 and fields[0][0] == 'G' and fields[0][1:].isdigit():
        rows[fields[0]] = parse(' '.join(fields[7:]))
assert len(rows) == 63
selected = {tag: edges for tag, edges in rows.items()
            if triangle_free(edges) and matching_number(edges) == 2}
assert selected == actual
for tag, edges in sorted(selected.items()):
    assert len(edges) == 6 and cover_number(edges) == 2
    print('CENSUS', tag, EXPECTED[tag], 'matching=2 cover=2')
print('CENSUS_SHA256', hashlib.sha256(data).hexdigest())
print('PASS: 11 cover descriptions give exactly 10 graph types; exact keys agree with the 63-row census.')
