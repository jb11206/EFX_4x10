#!/usr/bin/env python3
"""Pro prompt 102: supplementary exact support census, standard library only.

Usage: python3 -I -S -B residual_census.py --write
       python3 -I -S -B residual_census.py --verify

No price/source realization, EFX existence, or Lean claim is made by this file.
See README.md for every necessary hand condition and the quotient convention.
"""
import argparse
import hashlib
import itertools as it
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABELS = ['a', 'b', 'c0', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6']
SHAPES = ('same_private', 'split_private', 'isolate')
ALL = (1 << 9) - 1
EXTERIOR = ALL ^ 3


def physical_edges(shape):
    edges = [(0, 1)]
    if shape == 'same_private':
        edges += [(h, x) for x in range(2, 7) for h in (0, 1)]
        edges += [(0, 7), (0, 8)]
    elif shape == 'split_private':
        edges += [(h, x) for x in range(2, 7) for h in (0, 1)]
        edges += [(0, 7), (1, 8)]
    elif shape == 'isolate':
        edges += [(h, x) for x in range(2, 8) for h in (0, 1)]
    else:
        raise ValueError(shape)
    assert len(edges) == 13
    return edges


def threshold_books(edges):
    """Nested hub books with ab, or a single star without ab."""
    edge_index = {e: j for j, e in enumerate(edges)}
    out = set()

    def add(candidate):
        if all(e in edge_index for e in candidate):
            out.add(sum(1 << edge_index[e] for e in candidate))

    for high, low in ((0, 1), (1, 0)):
        for statuses in it.product(range(3), repeat=7):
            candidate = {(0, 1)}
            for x, status in zip(range(2, 9), statuses):
                if status >= 1:
                    candidate.add((high, x))
                if status >= 2:
                    candidate.add((low, x))
            add(candidate)
        spokes = [(high, x) for x in range(2, 9)
                  if (high, x) in edge_index]
        for subset in range(1 << len(spokes)):
            add({e for j, e in enumerate(spokes) if subset >> j & 1})
    for x in range(2, 9):
        add({(0, x), (1, x)})
    out.discard(0)
    return out


def books_by_forbidden_quartets(edges):
    """Independent exhaustive predicate: no induced P4, C4, or 2K2."""
    quartets = []
    for four in it.combinations(range(9), 4):
        pairs = [(j, e) for j, e in enumerate(edges) if set(e) <= set(four)]
        quartets.append((four, pairs))
    out = set()
    for mask in range(1, 1 << len(edges)):
        good = True
        for four, pairs in quartets:
            deg = {v: 0 for v in four}
            count = 0
            for j, (u, v) in pairs:
                if mask >> j & 1:
                    count += 1
                    deg[u] += 1
                    deg[v] += 1
            ds = sorted(deg.values())
            if ((count == 2 and ds == [1, 1, 1, 1]) or
                (count == 3 and ds == [1, 1, 2, 2]) or
                (count == 4 and ds == [2, 2, 2, 2])):
                good = False
                break
        if good:
            out.add(mask)
    return out


def row_info(mask, edges):
    degrees = [0] * 9
    heights = [0, 0]
    mates = set()
    for j, (u, v) in enumerate(edges):
        if mask >> j & 1:
            degrees[u] += 1
            degrees[v] += 1
            if v >= 2:
                heights[u] += 1
                mates.add(v)
    return {'paid_edges': mask.bit_count(), 'core_paid': bool(mask & 1),
            'hub_spoke_heights': heights, 'exterior_mates': len(mates),
            'ordinary_degrees': degrees}


def retained_guard(A, B, edges):
    aa = [set(e) for j, e in enumerate(edges) if A >> j & 1]
    for j, e in enumerate(edges):
        if not (B >> j & 1):
            continue
        remaining = [q for q in aa if not q.intersection(e)]
        if len(remaining) <= 4 and (not remaining or set.intersection(*remaining)):
            return True
    return False


def hand_stage(A, B, edges):
    """0 fails old gates; 1 old hand residual; 2 strengthened hand residual."""
    full = (1 << len(edges)) - 1
    if A == full or B == full:
        return 0
    if not (retained_guard(A, B, edges) and retained_guard(B, A, edges)):
        return 0
    rows = [row_info(x, edges) for x in (A, B)]
    if any(max(r['ordinary_degrees']) >= 7 for r in rows):
        return 0
    if any(min(r['hub_spoke_heights']) >= 4 for r in rows):
        return 0
    if (all(r['exterior_mates'] >= 4 for r in rows) and
            any(min(r['hub_spoke_heights']) == 3 for r in rows)):
        return 1
    return 2


def canonical(A, B, edges, shape):
    """Sort exterior colour signatures within each physical neighbour type."""
    lookup = {e: j for j, e in enumerate(edges)}
    rows = []
    for mask in (A, B):
        row = [int(bool(mask & 1))]
        for x in range(2, 9):
            row.append(sum(1 << h for h in (0, 1)
                           if (h, x) in lookup and mask >> lookup[h, x] & 1))
        rows.append(row)
    variants = []
    for swap_rows in (False, True):
        r0, r1 = rows[::-1] if swap_rows else rows
        for swap_hubs in ((False,) if shape == 'same_private' else (False, True)):
            def conv(s):
                return ((s & 1) << 1) | ((s & 2) >> 1) if swap_hubs else s
            groups = [[] for _ in range(4)]
            for s0, s1 in zip(r0[1:], r1[1:]):
                s0, s1 = conv(s0), conv(s1)
                groups[s0 | s1].append((s0, s1))
            variants.append((r0[0], r1[0]) +
                            tuple(tuple(sorted(g)) for g in groups))
    return min(variants)


def representative(key, edges):
    """Reconstruct deterministic physical row masks from the orbit key."""
    lookup = {e: j for j, e in enumerate(edges)}
    groups = [[] for _ in range(4)]
    for x in range(2, 9):
        kind = sum(1 << h for h in (0, 1) if (h, x) in lookup)
        groups[kind].append(x)
    masks = [key[0], key[1]]
    for kind, vertices in enumerate(groups):
        assert len(vertices) == len(key[kind + 2])
        for x, pair in zip(vertices, key[kind + 2]):
            for r, status in enumerate(pair):
                for h in (0, 1):
                    if status >> h & 1:
                        masks[r] |= 1 << lookup[h, x]
    return tuple(masks)


def canonical_bruteforce_masks(A, B, edges, shape):
    """Different quotient audit: enumerate every physical graph automorphism."""
    lookup = {e: j for j, e in enumerate(edges)}
    groups = [[] for _ in range(4)]
    for x in range(2, 9):
        groups[sum(1 << h for h in (0, 1) if (h, x) in lookup)].append(x)
    best = None
    for swap in ((False,) if shape == 'same_private' else (False, True)):
        conv = (lambda s: ((s & 1) << 1) | ((s & 2) >> 1)) if swap else (lambda s: s)
        options = [list(it.permutations(groups[conv(k)])) for k in range(4)]
        for chosen in it.product(*options):
            mapping = {0: int(swap), 1: int(not swap)}
            for original, targets in zip(groups, chosen):
                mapping.update(zip(original, targets))
            mapped = []
            for mask in (A, B):
                new = 0
                for j, (u, v) in enumerate(edges):
                    if mask >> j & 1:
                        pair = tuple(sorted((mapping[u], mapping[v])))
                        new |= 1 << lookup[pair]
                mapped.append(new)
            value = tuple(sorted(mapped))
            best = value if best is None else min(best, value)
    return best


def vertex_mask(items):
    return sum(1 << i for i in items)


def packet_labels(mask):
    return [LABELS[i] for i in range(9) if mask >> i & 1]


def edge_labels(mask, edges):
    return [[LABELS[u], LABELS[v]] for j, (u, v) in enumerate(edges) if mask >> j & 1]


def source_charts(A, B, edges):
    """Necessary source screen; bit-mask implementation, no price converse."""
    edge_vertices = [vertex_mask(e) for e in edges]
    packet_pairs = [sum(1 << j for j, e in enumerate(edge_vertices) if p & e == e)
                    for p in range(1 << 9)]
    spoke_mates = [sum(1 << x for x in range(2, 9)
                       if any(z >> j & 1 and e[1] == x
                              for j, e in enumerate(edges))) for z in (A, B)]

    def inactive_allowed(packet):
        return not (packet & ~EXTERIOR == 0 and
                    spoke_mates[0] & ~packet and spoke_mates[1] & ~packet)

    out = []
    for tt in it.combinations(range(9), 3):
        T = vertex_mask(tt)
        if packet_pairs[T] & A or not inactive_allowed(T):
            continue
        rest = ALL ^ T
        available = [i for i in range(9) if rest >> i & 1]
        for vv in it.combinations(available, 2):
            V = vertex_mask(vv)
            S = rest ^ V
            if not packet_pairs[V] & B or packet_pairs[S] & A:
                continue
            if V == 3 and all(packet_pairs[3 | (1 << x)] & A for x in range(2, 9)):
                continue  # exact flexible-core-bank lemma, at selected source
            vetoes = []
            for xx in it.combinations([i for i in range(9) if S >> i & 1], 3):
                X = vertex_mask(xx)
                if not packet_pairs[ALL ^ (X | T)] & A:
                    vetoes.append(('B', X))
                if inactive_allowed(X):
                    vetoes.append(('inactive', X))
            if vetoes:
                out.append((S, V, T, tuple(vetoes)))
        for ss in it.combinations(available, 3):
            S = vertex_mask(ss)
            V = rest ^ S
            if packet_pairs[S] & A or packet_pairs[V] & A:
                continue
            vetoes = []
            for j, E in enumerate(edge_vertices):
                if B >> j & 1 and E & S == E and not packet_pairs[ALL ^ (E | T)] & A:
                    vetoes.append(('B_pair', E))
            if vetoes:
                out.append((S, V, T, tuple(vetoes)))
    return sorted(out)


def source_charts_independent(A, B, edges):
    """Independent exhaustive 3-colouring and set implementation."""
    I, F = set(range(9)), set(range(2, 9))
    aa = [set(e) for j, e in enumerate(edges) if A >> j & 1]
    bb = [set(e) for j, e in enumerate(edges) if B >> j & 1]
    am = {next(iter(e - {0, 1})) for e in aa if e != {0, 1}}
    bm = {next(iter(e - {0, 1})) for e in bb if e != {0, 1}}
    def acold(packet):
        return not any(e <= packet for e in aa)
    def reserve_permits(packet):
        return not (packet <= F and am - packet and bm - packet)
    out = []
    for colour in it.product(range(3), repeat=9):
        sizes = tuple(colour.count(k) for k in range(3))
        if sizes not in ((4, 2, 3), (3, 3, 3)):
            continue
        S, V, T = [{i for i, c in enumerate(colour) if c == k} for k in range(3)]
        if not acold(S) or not acold(T) or not reserve_permits(T):
            continue
        vetoes = []
        if len(V) == 2:
            if V not in bb:
                continue
            if V == {0, 1} and all(any(e <= {0, 1, x} for e in aa) for x in F):
                continue
            for omit in sorted(S):
                X = S - {omit}
                if acold(I - X - T):
                    vetoes.append(('B', vertex_mask(X)))
                if reserve_permits(X):
                    vetoes.append(('inactive', vertex_mask(X)))
            # Match the primary representation's lexicographic combination order.
            vetoes.sort(key=lambda z: (tuple(i for i in range(9) if z[1] >> i & 1), z[0]))
        else:
            if not acold(V):
                continue
            for e in bb:
                if e <= S and acold(I - e - T):
                    vetoes.append(('B_pair', vertex_mask(e)))
            vetoes.sort(key=lambda z: edges.index(tuple(i for i in range(9) if z[1] >> i & 1)))
        if vetoes:
            out.append((vertex_mask(S), vertex_mask(V), vertex_mask(T), tuple(vetoes)))
    return sorted(out)


def format_chart(chart):
    S, V, T, vetoes = chart
    return {'padded_deficient_S': packet_labels(S), 'other_active_V': packet_labels(V),
            'inactive_T': packet_labels(T),
            'conservative_veto_options': [{'row_role': role, 'packet': packet_labels(packet)}
                                          for role, packet in vetoes]}


def height_key(A, B, edges):
    rows = []
    for mask in (A, B):
        info = row_info(mask, edges)
        r, s = sorted(info['hub_spoke_heights'], reverse=True)
        rows.append((r, s, int(info['core_paid'])))
    return tuple(sorted(rows, reverse=True))


def enumerate_orbits(edges, shape, independent=False):
    books = books_by_forbidden_quartets(edges) if independent else threshold_books(edges)
    full = (1 << len(edges)) - 1
    orbits = {}
    if independent:
        ordered = sorted(books)
        pairs = ((A, B) for i, A in enumerate(ordered) for B in ordered[i:] if A | B == full)
    else:
        def pairs_by_complement():
            for A in sorted(books):
                need, extra = full ^ A, A
                while True:
                    B = need | extra
                    if B >= A and B in books:
                        yield A, B
                    if extra == 0:
                        break
                    extra = (extra - 1) & A
        pairs = pairs_by_complement()
    for A, B in pairs:
        key = canonical(A, B, edges, shape)
        orbits[key] = representative(key, edges)
    return books, orbits


def make_catalogue(verify_independent=False):
    result = {'schema': 'pro-prompt-102-residual-supports-v1',
              'status': 'Necessary support records only; not numerical bad profiles or whole-leaf closure.',
              'label_order': LABELS,
              'hand_stages': ['reciprocal retained-bank guard; no full author; no ordinary degree >=7; no row with both hub spoke heights >=4',
                              'add: no row with lesser hub height 3 when both active rows have >=4 exterior mates'],
              'source_screen': 'Two separate designated orientations; widths (S,V,T)=(3,3,3),(4,2,3); independent S,T and tripod V; actual B bank/veto pair; flexible core-bank exclusion; funded-inactive exterior reserve; necessary append-veto guards. No source-price feasibility converse.',
              'graphs': [], 'records': []}
    for shape in SHAPES:
        edges = physical_edges(shape)
        books, orbits = enumerate_orbits(edges, shape)
        if verify_independent:
            other_books, other = enumerate_orbits(edges, shape, True)
            assert books == other_books, (shape, 'threshold-book mismatch')
            assert orbits == other, (shape, 'whole support quotient mismatch')
        old = {key: pair for key, pair in orbits.items() if hand_stage(*pair, edges) >= 1}
        surviving = {key: pair for key, pair in old.items() if hand_stage(*pair, edges) == 2}
        hist = Counter()
        source_survives = 0
        brute_keys = set()
        for number, (key, (A, B)) in enumerate(sorted(surviving.items()), 1):
            charts = [source_charts(A, B, edges), source_charts(B, A, edges)]
            if verify_independent:
                assert charts[0] == source_charts_independent(A, B, edges), (shape, number, 'A source mismatch')
                assert charts[1] == source_charts_independent(B, A, edges), (shape, number, 'B source mismatch')
                brute = canonical_bruteforce_masks(A, B, edges, shape)
                assert brute not in brute_keys, (shape, number, 'duplicate true automorphism orbit')
                brute_keys.add(brute)
            flags = bool(charts[0] and charts[1])
            source_survives += flags
            hk = height_key(A, B, edges)
            hist[str(hk)] += 1
            record = {'id': f'{shape}-{number:03d}', 'shape': shape,
                      'row_masks': [A, B], 'row_A_edges': edge_labels(A, edges),
                      'row_B_edges': edge_labels(B, edges), 'row_A': row_info(A, edges),
                      'row_B': row_info(B, edges), 'height_signature': hk,
                      'source_counts_A_B': [len(x) for x in charts],
                      'survives_source_screen': flags,
                      'first_source_A_B': [format_chart(x[0]) if x else None for x in charts]}
            result['records'].append(record)
        graph = {'shape': shape, 'physical_edges': edge_labels((1 << 13) - 1, edges),
                 'nonempty_threshold_books': len(books), 'all_two_author_orbits': len(orbits),
                 'after_initial_hand_exclusions': len(old), 'after_height_three_exclusion': len(surviving),
                 'after_necessary_source_screen': source_survives,
                 'height_signature_histogram': dict(sorted(hist.items()))}
        result['graphs'].append(graph)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    data = make_catalogue(verify_independent=args.verify)
    target = HERE / 'residual_supports.json'
    encoded = json.dumps(data, indent=2, sort_keys=True) + '\n'
    if args.write:
        target.write_text(encoded, encoding='utf-8')
    else:
        stored = json.loads(target.read_text(encoding='utf-8'))
        assert stored == json.loads(encoded), 'Saved catalogue differs from independent replay.'
    for graph in data['graphs']:
        print(graph['shape'],
              'books=' + str(graph['nonempty_threshold_books']),
              'all_orbits=' + str(graph['all_two_author_orbits']),
              'initial_hand_residual=' + str(graph['after_initial_hand_exclusions']),
              'height3_residual=' + str(graph['after_height_three_exclusion']),
              'necessary_source_residual=' + str(graph['after_necessary_source_screen']))
    print('hand_residual_total=' + str(len(data['records'])))
    print('necessary_source_residual_total=' + str(sum(r['survives_source_screen'] for r in data['records'])))
    print('catalogue_sha256=' + hashlib.sha256(encoded.encode()).hexdigest())
    print('Independent replay passed.' if args.verify else 'Catalogue written; run --verify.')


if __name__ == '__main__':
    main()
