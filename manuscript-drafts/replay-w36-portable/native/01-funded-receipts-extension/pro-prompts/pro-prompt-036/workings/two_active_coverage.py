#!/usr/bin/env python3
"""Independent, exact support-coverage audit for Pro prompt 36 (two active rows).

No Lean, solver, floating point, price-realisation assertion, or source inference.
The graph enumeration starts from one edge and grows every five-edge graph
on at most nine nonisolated vertices. Every current-price threshold row passes
the necessary isolated/universal peeling test. The final comparison checks
full physical-author keys, not just denominators, against the frozen 80-book
ledger. Run with Python 3's standard library, passing the ledger path if needed.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import sys


def edge(a, b):
    return tuple(sorted((a, b)))


def edges(values):
    return tuple(sorted(edge(*e) for e in values))


def vertex_set(graph):
    return set(v for e in graph for v in e)


def degree_orders(graph):
    """All relabellings compatible with putting degree classes in fixed order."""
    degrees = Counter(v for e in graph for v in e)
    classes = defaultdict(list)
    for v in sorted(degrees):
        classes[degrees[v]].append(v)
    groups = [classes[d] for d in sorted(classes)]
    for permuted in product(*(permutations(g) for g in groups)):
        old_order = sum(permuted, ())
        yield {old: new for new, old in enumerate(old_order)}


def mapped(graph, mapping):
    return edges((mapping[a], mapping[b]) for a, b in graph)


@lru_cache(None)
def canonical_graph(graph):
    best, witness = None, None
    for mapping in degree_orders(graph):
        candidate = mapped(graph, mapping)
        if best is None or candidate < best:
            best, witness = candidate, tuple(sorted(mapping.items()))
    return best, witness


def all_five_graphs():
    current = {((0, 1),)}
    for count in range(2, 6):
        following = set()
        for graph in current:
            n = len(vertex_set(graph))
            # A new edge has zero, one, or two new endpoints. Their labels are
            # n,n+1. Including an endpoint n+1 alone merely duplicates a case.
            for a, b in combinations(range(n + 2), 2):
                if (a, b) in graph:
                    continue
                candidate = edges((*graph, (a, b)))
                if len(vertex_set(candidate)) <= 9:
                    following.add(canonical_graph(candidate)[0])
        current = following
        assert all(len(g) == count for g in current)
    return current


def threshold_necessary(row, vertices):
    remaining = set(vertices)
    while remaining:
        degree = {v: sum(v in e and set(e) <= remaining for e in row)
                  for v in remaining}
        removable = [v for v in remaining
                     if degree[v] == 0 or degree[v] == len(remaining) - 1]
        if not removable:
            return False
        remaining.remove(min(removable))
    return True


def decode(graph, mask):
    return tuple(e for i, e in enumerate(graph) if mask & (1 << i))


def encode(graph, row):
    positions = {e: i for i, e in enumerate(graph)}
    return sum(1 << positions[e] for e in row)


@lru_cache(None)
def automorphisms(graph):
    return tuple(tuple(sorted(m.items())) for m in degree_orders(graph)
                 if mapped(graph, m) == graph)


@lru_cache(None)
def book_key(graph, first, second):
    candidates = []
    for pairs in automorphisms(graph):
        m = dict(pairs)
        a = encode(graph, mapped(decode(graph, first), m))
        b = encode(graph, mapped(decode(graph, second), m))
        candidates.append(tuple(sorted((a, b))))
    return min(candidates)


def input_key(first, second):
    graph = edges(set(first) | set(second))
    canonical, pairs = canonical_graph(graph)
    m = dict(pairs)
    a = encode(canonical, mapped(first, m))
    b = encode(canonical, mapped(second, m))
    return canonical, book_key(canonical, a, b)


SHAPES = {
    '01 14 23 24 34': 'attached-triangle-tail',
    '01 25 34 35 45': 'detached-paw-and-edge',
    '01 26 36 46 56': 'detached-four-star-and-edge',
    '02 03 12 13 23': 'diamond',
    '02 12 34 35 45': 'detached-triangle-and-two-star',
    '03 14 23 24 34': 'split-leaves-triangle',
    '03 15 25 34 45': 'fork-tail',
    '04 12 13 24 34': 'square-plus-pendant',
    '04 14 23 24 34': 'same-centre-triangle',
    '04 14 25 35 45': 'balanced-adjacent-double-star',
    '04 15 25 35 45': 'unbalanced-adjacent-double-star',
    '05 15 25 35 45': 'five-spoke-star',
    '05 15 26 36 46': 'detached-three-and-two-stars',
}


def parse_row(s):
    return edges(tuple(map(int, e)) for e in s.split(','))


def dispatch(shape, graph, a, b):
    first, second = map(set, (decode(graph, a), decode(graph, b)))
    height = max(len(first), len(second))
    match = any(not (set(e) & set(f)) for e in first for f in second)
    if shape == 'five-spoke-star':
        assert 3 <= height <= 5
        if height == 5:
            return 'exit: full-author-star'
        if height == 3:
            return 'prompt: 14' if first & second else 'prompt: 13'
        return 'prompt: 15' if min(len(first), len(second)) == 1 else 'prompt: 16'
    if shape == 'same-centre-triangle':
        if not match:
            assert height == 5
            return 'exit: common-payer-nonstar'
        if height == 5:
            return 'exit: same-centre-H5'
        assert height in (3, 4)
        return 'prompt: ' + str(17 if height == 3 else 18)
    if shape == 'split-leaves-triangle':
        assert height in (3, 4)
        return 'prompt: ' + str(19 if height == 3 else 20)
    if shape == 'diamond':
        return 'prompt: ' + str(21 if height == 5 else 22)
    if shape == 'unbalanced-adjacent-double-star':
        degree = Counter(v for e in graph for v in e)
        large = next(v for v in degree if degree[v] == 4)
        small = next(v for v in degree if degree[v] == 2)
        centre = edge(large, small)
        rows = (first, second)
        large_private = {e for e in graph if large in e and small not in e}
        small_private = {e for e in graph if small in e and large not in e}
        large_row = next(i for i in (0, 1) if large_private <= rows[i])
        small_row = next(i for i in (0, 1) if small_private <= rows[i])
        assert large_row != small_row
        assert all(e not in rows[small_row] for e in large_private)
        assert all(e not in rows[large_row] for e in small_private)
        paid = {i for i in (0, 1) if centre in rows[i]}
        if paid == {large_row}:
            return 'prompt: 23'
        if paid == {large_row, small_row}:
            return 'prompt: 24'
        assert paid == {small_row}
        return 'prompt: 25'
    if shape in ('attached-triangle-tail', 'detached-paw-and-edge',
                 'detached-triangle-and-two-star'):
        for one, other in ((first, second), (second, first)):
            for triangle in combinations(vertex_set(graph), 3):
                if set(combinations(sorted(triangle), 2)) <= one:
                    if all(set(e).isdisjoint(triangle) for e in other):
                        return 'exit: retained-bank-triangle-gate'
        assert shape == 'attached-triangle-tail'
        return 'exit: attached-tail-hand'
    assert shape in ('detached-four-star-and-edge', 'detached-three-and-two-stars',
                     'square-plus-pendant', 'fork-tail',
                     'balanced-adjacent-double-star')
    return 'exit: ' + shape


def run():
    graphs = all_five_graphs()
    assert len(graphs) == 25
    metadata = {}
    for public, name in SHAPES.items():
        graph = edges(tuple(map(int, e)) for e in public.split())
        metadata[canonical_graph(graph)[0]] = (public, name)
    actual = set()
    stats = defaultdict(Counter)
    scopes = Counter()
    for graph in sorted(graphs):
        vertices = vertex_set(graph)
        masks = [m for m in range(1, 32)
                 if threshold_necessary(decode(graph, m), vertices)]
        books = {book_key(graph, a, b)
                 for a in masks for b in masks if (a | b) == 31}
        if not books:
            continue
        assert graph in metadata
        public, name = metadata[graph]
        for a, b in books:
            actual.add((graph, (a, b)))
            target = dispatch(name, graph, a, b)
            scopes[target] += 1
            stats[public]['total'] += 1
            stats[public]['explicit' if target.startswith('prompt:') else 'complement'] += 1
    assert len(actual) == 80 and len(stats) == 13
    assert sum(c for k, c in scopes.items() if k.startswith('prompt:')) == 51
    assert sum(c for k, c in scopes.items() if k.startswith('exit:')) == 29
    ledger = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('two-active-published-ledger.jsonl')
    raw = ledger.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == 'd2712ca79b7dfa68c6a0e58d5fbcc3b208cfadfc1d66d76a4999fab145912599'
    assert hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest() == '29c078cf665b213369439375e318de7d48e3b1ed'
    # The source blob is compared by exact keys below; print SHA256 to make
    # any alternate source snapshot visible without treating labels as facts.
    published = set()
    rows = [json.loads(line) for line in raw.decode().splitlines() if line]
    assert len(rows) == 80
    for record in rows:
        first, second = parse_row(record[1]), parse_row(record[2])
        canonical, pair = input_key(first, second)
        claimed_graph = edges(tuple(map(int, e)) for e in record[0].split())
        assert canonical_graph(claimed_graph)[0] == canonical
        published.add((canonical, pair))
    assert len(published) == 80 and actual == published
    print('PASS: all 25 five-edge physical shapes on at most nine nonisolates generated')
    print('PASS: 13 two-active shapes, 80 author-book orbits')
    print('PASS: all 80 keys equal frozen published ledger, with no omissions or duplicates')
    print('Ledger SHA256:', hashlib.sha256(raw).hexdigest())
    print('Canonical graph | support orbits | explicit prompts 13-25 | prompt-36 complement')
    for public, c in sorted(stats.items()):
        print(f"{public} | {c['total']} | {c['explicit']} | {c['complement']}")
    print('Dispatch counts:')
    for target, count in sorted(scopes.items()):
        print(f'{target}: {count}')
    print('PASS: explicit 51 + complement 29 = 80; no source or valuation feasibility inferred')


if __name__ == '__main__':
    run()
