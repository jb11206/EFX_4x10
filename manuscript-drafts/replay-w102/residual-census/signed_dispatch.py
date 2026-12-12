#!/usr/bin/env python3
"""Count-free source dispatch adapted for Pro prompt 102.

The set-based implementation reproduces the operators of the archived
upstream_finite_dispatch.py, Git blob 2d31ac7ee1a1182804ddf724d47a10145e9e8c66.
Changes: (1) exclude padded widths (3,2,4), proved separately impossible;
(2) exclude an actual ab bank satisfying the published flexible-bank lemma;
(3) use the proved ordinal exchange of a B-veto head inside A-independent S.
The independent bit-mask implementation checks every surviving source chart.

python3 -I -S -B signed_dispatch.py --write
python3 -I -S -B signed_dispatch.py --verify

The output is a necessary-source ledger, never a feasible-price witness.
"""
import argparse
import hashlib
import itertools as it
import json
from functools import lru_cache
from pathlib import Path

LABELS = ['a', 'b', 'c0', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6']
SHAPES = ('same_private', 'split_private', 'isolate')

HERE = Path(__file__).resolve().parent
GOODS = frozenset(range(9))
FULL = (1 << 9) - 1


def subsets(goods, count):
    return [frozenset(c) for c in it.combinations(sorted(goods), count)]


def set_dispatch(A, B):
    """Set/permutation implementation of the published actual-source tests."""
    books = (A, B)
    degrees = [{g: sum(g in edge for edge in book) for g in GOODS} for book in books]
    trios, fours = subsets(GOODS, 3), subsets(GOODS, 4)

    @lru_cache(None)
    def paid(row, packet):
        return any(edge <= packet for edge in books[row])

    def independent_A(packet):
        return not paid(0, packet)

    @lru_cache(None)
    def ge(row, x, y):
        if x & y:
            return ge(row, x - y, y - x)
        if len(x) < len(y):
            return False
        if not y:
            return True
        if any(all(degrees[row][g] > degrees[row][h]
                   for g, h in zip(injection, sorted(y)))
               for injection in it.permutations(x, len(y))):
            return True
        if len(y) == 1 and paid(row, x):
            return True
        if len(y) == 2 and not paid(row, y) and paid(row, x):
            return True
        return (len(x) == 3 and len(y) == 2 and
                any(x - {g} in books[row] and
                    any(degrees[row][g] > degrees[row][h] for h in y)
                    for g in x))

    @lru_cache(None)
    def two_reserves(z):
        for e in A:
            if e & z:
                continue
            for f in B:
                if f & (z | e):
                    continue
                if all(q not in B or ge(1, f, q) for q in (z - {g} for g in z)):
                    return True
        return False

    @lru_cache(None)
    def complete(t, basis):
        for x in subsets(GOODS - t, 3):
            y = GOODS - t - x
            if not paid(0, x) or not ge(1, y, basis):
                continue
            if any(q in A and not ge(0, x, q) for q in (y - {g} for g in y)):
                continue
            if any(q in B and not ge(1, y, q) for q in (x - {g} for g in x)):
                continue
            return True
        return False

    def veto_swap(s, t, v, x):
        # S is A-independent in every enumerated source. Replacing a
        # cheaper t-good by the omitted g preserves the real B-veto gain.
        for omitted in x:
            replacement = s - {omitted}
            if ge(1, replacement, x) and paid(0, v | {omitted}):
                return True
        return False

    triangles = [z for z in trios if all(z - {g} in A for g in z)]
    banks = [edge for edge in B if all(edge & triangle for triangle in triangles)]
    result = set()
    for width in (3, 4):
        for s in (trios if width == 3 else fours):
            if not independent_A(s):
                continue
            # New count-free width lemma excludes T of size four.
            for t in trios:
                if s & t or not independent_A(t):
                    continue
                v = GOODS - s - t
                if not ((len(v) == 2 and v in banks) or
                        (len(v) == 3 and independent_A(v))):
                    continue
                if two_reserves(t):
                    continue
                # New application of the already published flexible-bank lemma.
                if v == frozenset((0, 1)) and all(paid(0, v | {x}) for x in GOODS - v):
                    continue
                if width == 3:
                    es = [e for e in banks if e <= s and independent_A(GOODS - e - t)]
                    if not es:
                        continue
                    if complete(t, v) or all(complete(t, e) for e in es):
                        continue
                else:
                    if complete(t, v):
                        continue
                    b_possible = any(independent_A(GOODS - x - t) and not complete(t, x)
                                     and not veto_swap(s, t, v, x)
                                     for x in (s - {g} for g in s))
                    k_possible = any(not two_reserves(x) and independent_A(GOODS - v - x)
                                     for x in (s - {g} for g in s))
                    if not (b_possible or k_possible):
                        continue
                result.add((s, v, t))
    return result


def mask_dispatch(A, B):
    """Independent integer-mask implementation; degree injection uses sorting."""
    books = (tuple(sum(1 << g for g in e) for e in A),
             tuple(sum(1 << g for g in e) for e in B))
    degree = [[sum(bool(e & (1 << g)) for e in book) for g in range(9)] for book in books]
    pairs_in = [[any(p & e == e for e in books[r]) for p in range(1 << 9)] for r in range(2)]
    pair_sets = [set(b) for b in books]
    triples = [p for p in range(1 << 9) if p.bit_count() == 3]
    quadruples = [p for p in range(1 << 9) if p.bit_count() == 4]

    def heads(p):
        return [p ^ (1 << g) for g in range(9) if p >> g & 1]

    @lru_cache(None)
    def ge(row, left, right):
        common = left & right
        left ^= common
        right ^= common
        if left.bit_count() < right.bit_count():
            return False
        if not right:
            return True
        dl = sorted((degree[row][g] for g in range(9) if left >> g & 1), reverse=True)
        dr = sorted((degree[row][g] for g in range(9) if right >> g & 1), reverse=True)
        # A matching in this scalar strict-order relation exists iff the
        # largest |right| degrees on the left dominate the sorted right side.
        if all(a > b for a, b in zip(dl, dr)):
            return True
        if right.bit_count() == 1 and pairs_in[row][left]:
            return True
        if right.bit_count() == 2 and not pairs_in[row][right] and pairs_in[row][left]:
            return True
        if left.bit_count() == 3 and right.bit_count() == 2:
            for g in range(9):
                if left >> g & 1 and left ^ (1 << g) in pair_sets[row]:
                    if any(degree[row][g] > degree[row][h]
                           for h in range(9) if right >> h & 1):
                        return True
        return False

    @lru_cache(None)
    def reserves(z):
        for e in books[0]:
            for f in books[1]:
                if (e | f) & z or e & f:
                    continue
                if all(q not in pair_sets[1] or ge(1, f, q) for q in heads(z)):
                    return True
        return False

    @lru_cache(None)
    def finish(t, basis):
        rest = FULL ^ t
        for x in triples:
            if x & rest != x:
                continue
            y = rest ^ x
            if not pairs_in[0][x] or not ge(1, y, basis):
                continue
            if any(q in pair_sets[0] and not ge(0, x, q) for q in heads(y)):
                continue
            if any(q in pair_sets[1] and not ge(1, y, q) for q in heads(x)):
                continue
            return True
        return False

    def swap_exits(s, v, x):
        gap = s ^ x
        assert gap.bit_count() == 1
        g = gap.bit_length() - 1
        for q in range(9):
            if x >> q & 1 and degree[1][g] > degree[1][q] and pairs_in[0][v | (1 << q)]:
                return True
        return False

    triangles = [t for t in triples if all(q in pair_sets[0] for q in heads(t))]
    banks = [b for b in books[1] if all(b & t for t in triangles)]
    output = set()
    for s in triples + quadruples:
        if pairs_in[0][s]:
            continue
        for t in triples:
            if s & t or pairs_in[0][t]:
                continue
            v = FULL ^ (s | t)
            if v.bit_count() == 2:
                if v not in banks:
                    continue
            elif v.bit_count() == 3:
                if pairs_in[0][v]:
                    continue
            else:
                continue
            if reserves(t):
                continue
            if v == 3 and all(pairs_in[0][3 | (1 << x)] for x in range(2, 9)):
                continue
            if s.bit_count() == 3:
                candidates = [b for b in banks if b & s == b and not pairs_in[0][FULL ^ (b | t)]]
                if not candidates or finish(t, v) or all(finish(t, b) for b in candidates):
                    continue
            else:
                if finish(t, v):
                    continue
                poss_b = any(not pairs_in[0][FULL ^ (x | t)] and not finish(t, x)
                             and not swap_exits(s, v, x) for x in heads(s))
                poss_k = any(not reserves(x) and not pairs_in[0][FULL ^ (v | x)] for x in heads(s))
                if not (poss_b or poss_k):
                    continue
            output.add(tuple(frozenset(i for i in range(9) if p >> i & 1) for p in (s, v, t)))
    return output


def source_json(chart):
    s, v, t = chart
    return {'S': [LABELS[i] for i in sorted(s)],
            'V': [LABELS[i] for i in sorted(v)],
            'T': [LABELS[i] for i in sorted(t)]}


def ordered(charts):
    return sorted(charts, key=lambda chart: tuple(tuple(sorted(x)) for x in chart))


def produce(verify=False):
    raw = (HERE / 'residual_supports.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '5d95027fdb80468ebac94692c7976e06d13872f78a8b1c2f8e8e9146fc28805c', 'Unrecognized hand residual catalogue.'
    data = json.loads(raw)
    records = []
    summaries = {shape: {'input_orbits': 0, 'retained_orbits': 0} for shape in SHAPES}
    for record in data['records']:
        A, B = [frozenset(frozenset(LABELS.index(g) for g in e)
                         for e in record['row_' + r + '_edges']) for r in ('A', 'B')]
        charts = [set_dispatch(A, B), set_dispatch(B, A)]
        if verify:
            assert charts[0] == mask_dispatch(A, B), (record['id'], 'A chart mismatch')
            assert charts[1] == mask_dispatch(B, A), (record['id'], 'B chart mismatch')
        keep = bool(charts[0] and charts[1])
        summaries[record['shape']]['input_orbits'] += 1
        summaries[record['shape']]['retained_orbits'] += keep
        item = {'id': record['id'], 'shape': record['shape'],
                'row_A_edges': record['row_A_edges'], 'row_B_edges': record['row_B_edges'],
                'height_signature': record['height_signature'], 'source_counts_A_B': [len(c) for c in charts],
                'retained': keep}
        if keep:
            item['all_remaining_sources_A_B'] = [[source_json(c) for c in ordered(side)] for side in charts]
        records.append(item)
    upstream = (HERE / 'upstream_finite_dispatch.py').read_bytes()
    assert hashlib.sha256(upstream).hexdigest() == '38b8c2f63577874cbf3746fb20b90f8b115ad14789d24a212c024a18796eca71', 'Archived upstream bytes changed.'
    assert hashlib.sha1(b'blob ' + str(len(upstream)).encode() + b'\0' + upstream).hexdigest() == '2d31ac7ee1a1182804ddf724d47a10145e9e8c66'
    return {'schema': 'pro-prompt-102-signed-dispatch-v1',
            'status': 'Necessary source charts; retained charts are not price-realizability or counterexample claims.',
            'upstream_git_blob': '2d31ac7ee1a1182804ddf724d47a10145e9e8c66',
            'upstream_file_sha256': hashlib.sha256(upstream).hexdigest(),
            'upstream_path': '06-four-agents-ten-goods/analytical-continuation/exact-eight-two-active-triangle-gate/finite_dispatch.py',
            'new_source_rules': ['Exclude padded widths (3,2,4) by the two-agent Pareto-completion hand lemma.',
                                 'Exclude a true ab bank whenever every ab+x contains an A-funded pair, by the flexible-bank hand lemma at a fixed-U secondary source.',
                                 'For A-independent S of size four, replace a B-veto head X=S\\{g} by S\\{t} when degree_B(g)>degree_B(t) and an A-paid pair exists in V+{t}; this preserves the strict B gain and gives four funds.'],
            'summaries': summaries, 'records': records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--write', action='store_true')
    group.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = produce(args.verify)
    encoded = json.dumps(result, indent=2, sort_keys=True) + '\n'
    target = HERE / 'dispatch_residuals.json'
    if args.write:
        target.write_text(encoded)
    else:
        assert json.loads(target.read_text()) == json.loads(encoded), 'Saved dispatch differs from independent replay.'
    for shape in SHAPES:
        row = result['summaries'][shape]
        print(shape, str(row['input_orbits']) + ' -> ' + str(row['retained_orbits']))
    for row in result['records']:
        if row['retained']:
            print(row['id'], 'heights=' + str(row['height_signature']), 'sources=' + str(row['source_counts_A_B']))
    print('upstream_sha256=' + result['upstream_file_sha256'])
    print('dispatch_sha256=' + hashlib.sha256(encoded.encode()).hexdigest())
    print('Independent bit-mask replay passed.' if args.verify else 'Written; run --verify.')


if __name__ == '__main__':
    main()
