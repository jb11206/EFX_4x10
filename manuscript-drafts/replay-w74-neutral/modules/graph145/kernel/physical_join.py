#!/usr/bin/env python3
"""Physical compact-graph admission and native remainder.

Every actual threshold/no-K4 row is reconstructed directly from the nine
physical edges.  Tuples meeting a universal row family go to its price proof.
Every remaining full-union, >=3-active tuple is checked by the proved
subset-native-five lemma.  No old source-screen stream or C++ result is used.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
import hashlib
import json
from pathlib import Path
import struct

EDGES = ((0,1),(0,2),(0,7),(0,8),(1,2),(1,7),(1,8),(2,7),(2,8))
CORE = (0,1,2,7,8)
FAMILIES = (499,498,474,496,467,466,346,464)



def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def necessary_row(mask, k4_masks):
    if any(mask & four == four for four in k4_masks):
        return False
    adjacency = [set() for _ in range(9)]
    for k, (a,b) in enumerate(EDGES):
        if mask >> k & 1:
            adjacency[a].add(b)
            adjacency[b].add(a)
    vertices = set(range(9))
    while vertices:
        removable = [g for g in vertices if len(adjacency[g] & vertices) in (0,len(vertices)-1)]
        if not removable:
            return False
        vertices.remove(min(removable))
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('new_output')
    parser.add_argument('--witnesses')
    args = parser.parse_args()
    index = {frozenset(edge): k for k,edge in enumerate(EDGES)}
    k4_masks = []
    for four in combinations(range(9),4):
        pairs = [frozenset(pair) for pair in combinations(four,2)]
        if all(pair in index for pair in pairs):
            k4_masks.append(sum(1 << index[pair] for pair in pairs))
    assert len(k4_masks) == 2
    admitted = [mask for mask in range(512) if necessary_row(mask,k4_masks)]
    assert len(admitted) == 151
    actions = []
    for high in permutations((0,1,2)):
        for missing in permutations((7,8)):
            p = dict(zip(CORE, high + missing))
            actions.append(tuple(index[frozenset((p[a],p[b]))] for a,b in EDGES))
    assert len(set(actions)) == 12
    image = lambda mask,action: sum(1 << action[k] for k in range(9) if mask >> k & 1)
    family_rows = {row: [mask for mask in admitted if any(image(mask,p)==row for p in actions)]
                   for row in FAMILIES}
    removed = {mask for orbit in family_rows.values() for mask in orbit}
    assert len(removed) == 60 and sum(map(len,family_rows.values())) == 60
    remaining = [mask for mask in admitted if mask not in removed]
    assert len(remaining) == 91 and remaining[0] == 0
    degrees = {mask: [sum(bool(mask >> e & 1) and g in edge for e,edge in enumerate(EDGES))
                      for g in CORE] for mask in remaining}
    top = {}
    for mask in remaining:
        for subset in range(1,32):
            greatest = max(degrees[mask][g] for g in range(5) if subset >> g & 1)
            top[mask,subset] = sum(1 << g for g in range(5)
                                   if subset >> g & 1 and degrees[mask][g] == greatest)
    banks = []
    for omitted in CORE:
        four = set(CORE) - {omitted}
        options = [(p,q) for p,q in combinations(range(9),2)
                   if not set(EDGES[p]) & set(EDGES[q]) and set(EDGES[p]) | set(EDGES[q]) == four]
        assert options
        banks.append(options)

    @lru_cache(maxsize=None)
    def bankable(outside_books):
        # All three outside actual slots remain distinct, including equal books.
        sponsors = [sum(1 << owner for owner,book in enumerate(outside_books) if book >> e & 1)
                    for e in range(9)]
        answer = 0
        for label,options in enumerate(banks):
            for p,q in options:
                first,second = sponsors[p],sponsors[q]
                union = first | second
                if first and second and union & (union-1):
                    answer |= 1 << label
                    break
        return answer

    stream_hash = hashlib.sha256()
    witness_hash = hashlib.sha256()
    histogram = Counter()
    count = 0
    handle = Path(args.witnesses).open('w') if args.witnesses else None
    if handle:
        handle.write('record\tphysical_five_set\tphysical_subset\n')
    core_mask = sum(1 << g for g in CORE)
    for books in combinations_with_replacement(remaining,4):
        if not books[1] or books[0] | books[1] | books[2] | books[3] != 511:
            continue
        reserve = [bankable(books[:i] + books[i+1:]) for i in range(4)]
        found = None
        for subset in range(1,32):
            if not any(top[book,31] & ~subset == 0 for book in books):
                continue
            if all(top[book,subset] & ~reserve[i] == 0 for i,book in enumerate(books)):
                found = subset
                break
        assert found is not None, ('unclosed original-price book tuple', books)
        physical_subset = sum(1 << CORE[g] for g in range(5) if found >> g & 1)
        word = 145 | sum(book << (8+9*i) for i,book in enumerate(books))
        stream_hash.update(struct.pack('<Q',word))
        line = f'{word}\t{core_mask}\t{physical_subset}\n'
        witness_hash.update(line.encode())
        if handle:
            handle.write(line)
        count += 1
        histogram[found.bit_count()] += 1
    if handle:
        handle.close()
    assert count == 223095
    result = {
              'original_threshold_no_k4_row_masks':len(admitted), 'family_row_masks':len(removed),
              'remaining_row_masks':len(remaining), 'remaining_full_union_active_tuples':count,
              'subset_native_closed_tuples':count, 'hand_remainder':0,
              'core_physical_mask':core_mask, 'native_subset_size_histogram':dict(sorted(histogram.items())),
              'direct_tuple_stream_sha256':stream_hash.hexdigest(),
              'native_witness_body_sha256':witness_hash.hexdigest(),
              'physical_row_orbits':{str(k):v for k,v in family_rows.items()}}
    with Path(args.new_output).open('x') as stream:
        json.dump(result,stream,sort_keys=True)
        stream.write('\n')



if __name__ == '__main__':
    main()
