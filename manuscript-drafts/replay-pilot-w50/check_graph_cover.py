#!/usr/bin/env python3
"""Check all two-cover graph types on nine actual ordinary goods."""

from collections import defaultdict
from itertools import chain, permutations, product
from pathlib import Path
import json
import runpy
import sys


def canonical(edges):
    degree = [0] * 9
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1
    groups = defaultdict(list)
    for i, d in enumerate(degree):
        groups[d].append(i)
    cells = [groups[d] for d in sorted(groups)]
    signatures = (
        tuple(sorted(tuple(sorted((p.index(u), p.index(v)))) for u, v in edges))
        for orders in product(*(permutations(cell) for cell in cells))
        for p in [tuple(chain.from_iterable(orders))]
    )
    return min(signatures)


def all_two_cover():
    graphs = {}
    for e, shared in product(range(2), range(8)):
        if e and shared:
            continue
        for left in range(8):
            right = 7 - 2 * shared - e - left
            if right < left or 2 + left + right + shared > 9:
                continue
            shape = [(0, 1)] if e else []
            for offset, owners in enumerate([(0,)] * left + [(1,)] * right + [(0, 1)] * shared, 2):
                shape += [(o, offset) for o in owners]
            if len(shape) != 7 or set.intersection(*(set(z) for z in shape)):
                continue
            graphs.setdefault(canonical(shape), []).append([e, left, right, shared])
    return graphs


def read_key(text):
    edges = []
    for word in text.split():
        if len(word) != 2 or any(c not in "012345678" for c in word) or word[0] >= word[1]:
            raise ValueError("invalid physical edge: " + word)
        edges.append(tuple(map(int, word)))
    if len(edges) != 7 or len(edges) != len(set(edges)):
        raise ValueError("wrong physical size")
    return canonical(edges)


def main():
    template = runpy.run_path(str(Path(__file__).with_name("replay.py")))["LAYOUT"]
    keys = [k for _, _, graphs in template.values() for k in graphs]
    expected = all_two_cover()
    supplied = {read_key(k): k for k in keys}
    if len(keys) != len(supplied) or set(expected) != set(supplied) or len(expected) != 11:
        raise ValueError("nonexhaustive or duplicate physical graph coverage")
    for canonical_graph, cases in sorted(expected.items()):
        print(supplied[canonical_graph], "cover parameters", cases)
    print("PASS all 11 distinct nine-good nonstar triangle-free two-cover shapes")


if __name__ == "__main__":
    main()
