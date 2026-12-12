"""Independent exact necessary source-screen audit for Pro95.
The original no-K4 theorem is used; cap ten is not used.
Width-(2,2,4) is excluded by the checked Pro95 hand proof.

This file imports neither producer script. Its row census uses the
clique/nested-prefix form instead of threshold creation sequences. Its
source search uses integer vertex masks and omits the triangle-bank filter.
The mathematical meanings of the tests are proved in AUDIT.md and PROOF.md.
No Lean, solver, floating point arithmetic, network, or repository mutation.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
U = (1 << 9) - 1
VERTICES = tuple(range(9))
PAIR_ENDS = tuple(combinations(VERTICES, 2))
PAIR_INDEX = {p: i for i, p in enumerate(PAIR_ENDS)}
PAIR_VERTS = tuple((1 << a) | (1 << b) for a, b in PAIR_ENDS)
SUBSETS = {k: tuple(sum(1 << a for a in q) for q in combinations(VERTICES, k))
           for k in range(10)}
EDGE_WITHIN = tuple(sum(1 << i for i, p in enumerate(PAIR_VERTS) if p & s == p)
                    for s in range(512))


def indexes(mask):
    return tuple(i for i in VERTICES if mask >> i & 1)


def pairs(book):
    return tuple(PAIR_VERTS[i] for i in range(36) if book >> i & 1)


def degrees(book):
    return tuple(sum(bool(p & (1 << a)) for p in pairs(book)) for a in VERTICES)


def rename(book, old_order):
    new_label = {a: b for b, a in enumerate(old_order)}
    result = 0
    for i, (a, b) in enumerate(PAIR_ENDS):
        if book >> i & 1:
            result |= 1 << PAIR_INDEX[tuple(sorted((new_label[a], new_label[b])))]
    return result


def normal_form(a, b):
    answers = []
    for x, y in ((a, b), (b, a)):
        dx, dy = degrees(x), degrees(y)
        order = sorted(VERTICES, key=lambda i: (dx[i], dy[i]))
        answers.append((rename(x, order), rename(y, order)))
    return min(answers)


def prefix_rows():
    result = set()
    for k in range(2, 4):
        for tails in combinations_with_replacement(range(k), 9-k):
            if k * (k-1) // 2 + sum(tails) > 12:
                continue
            edge_list = list(combinations(range(k), 2))
            edge_list += [(i, k+j) for j, width in enumerate(tails)
                          for i in range(width)]
            mask = sum(1 << PAIR_INDEX[p] for p in edge_list)
            result.add(normal_form(mask, mask)[0])
    assert len(result) == 32
    return sorted(result)


def labelled_versions(book):
    groups = defaultdict(list)
    for i, d in enumerate(degrees(book)):
        groups[d].append(i)
    groups = list(groups.values())
    def fill(level, left, mapping):
        if level == len(groups):
            old_order = [None] * 9
            for old, new in mapping.items():
                old_order[new] = old
            yield rename(book, old_order)
            return
        old = groups[level]
        for take in combinations(left, len(old)):
            yield from fill(level+1, tuple(i for i in left if i not in take),
                            mapping | dict(zip(old, take)))
    return fill(0, VERTICES, {})


def make_catalogue():
    shapes = prefix_rows()
    by_size = defaultdict(set)
    for shape in shapes:
        by_size[shape.bit_count()].update(labelled_versions(shape))
    answer = set()
    for a in shapes:
        if a.bit_count() < 6:
            continue
        for size in range(1, a.bit_count()+1):
            for b in by_size[size]:
                joint = a | b
                if joint.bit_count() != 12:
                    continue
                if not any(joint & EDGE_WITHIN[U ^ cover] == 0 for cover in SUBSETS[3]) or any(joint & EDGE_WITHIN[U ^ cover] == 0 for cover in SUBSETS[2]) or not any((joint & EDGE_WITHIN[s]).bit_count()==3 for s in SUBSETS[3]):
                    continue
                answer.add(normal_form(a, b))
    return answer


def source_search(a, b):
    books = (a, b)
    banks = (pairs(a), pairs(b))
    ranks = (degrees(a), degrees(b))

    def independent(s):
        return not a & EDGE_WITHIN[s]

    def contains_paid(row, s):
        return bool(books[row] & EDGE_WITHIN[s])

    def literal_heads(s):
        return tuple(s ^ (1 << i) for i in indexes(s))

    @lru_cache(None)
    def lower_bound(row, x, y):
        x, y = x & ~y, y & ~x
        nx, ny = x.bit_count(), y.bit_count()
        if nx < ny:
            return False
        if not y:
            return True
        xs, ys = indexes(x), indexes(y)
        if any(all(ranks[row][g] > ranks[row][h] for g, h in zip(q, ys))
               for q in permutations(xs, ny)):
            return True
        if ny == 1 and contains_paid(row, x):
            return True
        if ny == 2 and not contains_paid(row, y) and contains_paid(row, x):
            return True
        if nx == 3 and ny == 2:
            return any(contains_paid(row, x ^ (1 << g)) and
                       any(ranks[row][g] > ranks[row][h] for h in ys) for g in xs)
        return False

    @lru_cache(None)
    def reserve_from_heads(t):
        for p in banks[0]:
            if p & t:
                continue
            for q in banks[1]:
                if q & (p | t):
                    continue
                if all(not contains_paid(1, head) or lower_bound(1, q, head)
                       for head in literal_heads(t)):
                    return True
        return False

    @lru_cache(None)
    def reserve_from_cash(t, cash):
        return any(not p & t and not q & (p | t) and lower_bound(1, q, cash)
                   for p in banks[0] for q in banks[1])

    @lru_cache(None)
    def full_triples(t, cash):
        for x in SUBSETS[3]:
            if x & t or not contains_paid(0, x):
                continue
            y = U ^ (t | x)
            if y.bit_count() != 3 or not lower_bound(1, y, cash):
                continue
            if any(contains_paid(0, h) and not lower_bound(0, x, h)
                   for h in literal_heads(y)):
                continue
            if any(contains_paid(1, h) and not lower_bound(1, y, h)
                   for h in literal_heads(x)):
                continue
            return True
        return False

    sources = []
    for ws, wt in ((3, 3), (4, 3)):
        for s in SUBSETS[ws]:
            if not independent(s):
                continue
            for t in SUBSETS[wt]:
                if s & t or not independent(t):
                    continue
                v = U ^ (s | t)
                if v.bit_count() == 2:
                    if not contains_paid(1, v):
                        continue
                elif not independent(v):
                    continue
                if reserve_from_cash(t, v):
                    continue
                if wt == 3 and reserve_from_heads(t):
                    continue
                if ws == 3:
                    # No triangle-bank predicate is used here. The actual
                    # vetoed B pair must avoid a residual A paid pair.
                    vetoes = [q for q in banks[1] if q & s == q and
                              independent(U ^ (q | t))]
                    if not vetoes:
                        continue
                    if wt == 3 and (full_triples(t, v) or
                                    all(full_triples(t, q) for q in vetoes)):
                        continue
                else:
                    if full_triples(t, v):
                        continue
                    # First allow any possible B veto that escapes its
                    # two explicit terminal constructions.
                    b_veto = any(independent(U ^ (x | t)) and
                                 not full_triples(t, x) for x in literal_heads(s))
                    # When B has no veto, its old bank pays all S-triple
                    # heads. Either inactive row can supply the funded x.
                    inactive_veto = any(not reserve_from_heads(x) and
                                        independent(U ^ (v | x))
                                        for x in literal_heads(s))
                    if not b_veto and not inactive_veto:
                        continue
                sources.append((s, t, v))
    return sources


def main():
    catalogue = make_catalogue()
    published = json.loads((HERE / 'structure_records.json').read_text())
    producer = {(int(r['A_mask']), int(r['B_mask'])) for r in published}
    assert len(producer) == len(published) == 4563
    assert catalogue == producer, 'Independent catalogue mismatch'
    print('Independent prefix catalogue agrees on all 4563 records.', flush=True)
    source_ledger = json.loads((HERE / 'source_check_ledger.json').read_text())
    expected_sources = {(r['A_mask'], r['B_mask']):
        [set(tuple(sum(1 << int(g) for g in block) for block in slot)
             for slot in r[key]) for key in ('sourceA', 'sourceB')]
        for r in source_ledger}
    assert set(expected_sources) == catalogue
    empty_a = empty_b = empty_both = joint_live = 0
    source_counts = []
    for index, (a, b) in enumerate(sorted(catalogue), 1):
        xa, xb = source_search(a, b), source_search(b, a)
        assert [set(xa), set(xb)] == expected_sources[(a, b)], \
            ('Independent source-slot mismatch', a, b)
        joint_live += bool(xa) and bool(xb)
        empty_a += not xa
        empty_b += not xb
        empty_both += not xa and not xb
        source_counts.append([a, b, len(xa), len(xb)])
        if index % 100 == 0:
            print('Independently checked sources for', index, 'supports.', flush=True)
    print('PASS: exact independently reproduced necessary source lists.', flush=True)
    assert joint_live == 503
    print('Joint necessary residuals:', joint_live, flush=True)
    print('Both oriented physical source lists agree for every support.')
    print('Empty A, empty B, empty both:', empty_a, empty_b, empty_both)
    print('Exact source-count digest:', hashlib.sha256(json.dumps(source_counts,
          separators=(',', ':')).encode()).hexdigest())


if __name__ == '__main__':
    main()

