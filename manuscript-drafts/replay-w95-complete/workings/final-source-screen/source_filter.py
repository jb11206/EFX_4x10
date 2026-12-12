"""Exact necessary-source exhaustion for the original Pro95 e=E=R leaf.

Standard library only. This consumes the proved 230-record residual and
applies only the original-price licences in FINAL-SOURCE-CERTIFICATE.md.
It uses no diagnostic cold-bank filter, solver, shifted price, or Lean.
The independent checker must compare every oriented marked source list.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import base64
import gzip
import hashlib
import json

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / 'finite-source-screen' / 'after-cofunded-survivors.json.gz.b64'
INPUT_SHA256 = '515527ff64c41f849aeb11c204562829b83745bfb408794d382db719f264353a'
G = frozenset('012345678')


def book(text):
    return frozenset(frozenset(edge) for edge in text.split())


def fmt(packet):
    return ''.join(sorted(packet))


def heads(packet):
    return tuple(packet - {good} for good in sorted(packet))


def has_triangle(edges):
    return any(all(frozenset(e) in edges for e in combinations(t, 2))
               for t in combinations(sorted(G), 3))


def source_filter(designated, other):
    books = (designated, other)
    degree = tuple({g: sum(g in edge for edge in edges) for g in G}
                   for edges in books)

    def contains_paid_pair(row, packet):
        return any(edge <= packet for edge in books[row])

    @lru_cache(None)
    def ge(row, left, right):
        """Sound sufficient original-price comparison; failure means unknown."""
        if left & right:
            return ge(row, left - right, right - left)
        if len(left) < len(right):
            return False
        if not right:
            return True
        if any(all(degree[row][g] > degree[row][h]
                   for g, h in zip(injection, sorted(right)))
               for injection in permutations(left, len(right))):
            return True
        if len(right) == 1 and contains_paid_pair(row, left):
            return True
        if (len(right) == 2 and not contains_paid_pair(row, right)
                and contains_paid_pair(row, left)):
            return True
        return (len(left) == 3 and len(right) == 2
                and any(left - {g} in books[row]
                        and any(degree[row][g] > degree[row][h] for h in right)
                        for g in left))

    @lru_cache(None)
    def retained_trio_exit(h, old_other_receipt):
        """h is an actual funded trio at the continuing inactive row."""
        for dd in designated:
            if dd & h:
                continue
            for aa in other:
                if aa & (dd | h):
                    continue
                keeps_old_budget = ge(1, aa, old_other_receipt)
                buys_actual_heads = all(head not in other or ge(1, aa, head)
                                        for head in heads(h))
                if keeps_old_budget or buys_actual_heads:
                    return True
        return False

    def filter_slot(s, q, old_p):
        """Return every remaining (true spare z, true omitted old-P atom p)."""
        assert len(s) == len(q) == len(old_p) == 3
        assert not (s & q or s & old_p or q & old_p)
        assert s | q | old_p == G
        # Actual mixed-source rank: other(Q) < other(P_old).
        if ge(1, q, old_p):
            return []
        kept = []
        for z in sorted(s):
            zset = frozenset(z)
            r = s - zset
            # The only surviving hand branch is e=E=R, genuinely other-paid.
            if r not in other:
                continue
            # Actual designated spare rank and other-row source/max-pair ranks.
            if any(degree[0][z] > degree[0][x] for x in r):
                continue
            if any(degree[1][z] > degree[1][x] for x in old_p | r):
                continue
            # The actual strong pair is strictly above the old funded triple.
            if ge(1, old_p, r):
                continue
            # Actual whole-Q and every P_old+z triple cost at most eta=D(R).
            if q != r and ge(0, q, r):
                continue
            if any(head != r and ge(0, head, r) for head in heads(old_p | zset)):
                continue
            # H=P_old is already closed. Keep every possible real mixed H.
            for p in sorted(old_p):
                h = (old_p - {p}) | zset
                # The actual strong bank R buys both real C-funded trios.
                if (contains_paid_pair(0, G - (r | h))
                        or contains_paid_pair(0, G - (r | q))):
                    continue
                if retained_trio_exit(h, old_p):
                    continue
                kept.append((z, p))
        return sorted(kept)

    return filter_slot


def main():
    raw = gzip.decompress(base64.b64decode(INPUT.read_bytes()))
    assert hashlib.sha256(raw).hexdigest() == INPUT_SHA256
    rows = json.loads(raw)
    assert len(rows) == 230
    ledger = []
    for index, row in enumerate(rows):
        a, b = book(row['A']), book(row['B'])
        assert len(a | b) == 12
        # Checked on the proved residual, not assumed for an arbitrary profile.
        assert has_triangle(a) and has_triangle(b)
        record = {key: row[key] for key in ('A_mask', 'B_mask', 'A', 'B')}
        record['index'] = index
        for own, peer, key in ((a, b, 'sourceA'), (b, a, 'sourceB')):
            test = source_filter(own, peer)
            kept = []
            for slot in row[key]:
                s, q, old_p = map(frozenset, slot)
                # All width-(3,2,3) sources of triangle nominees now exit.
                if len(s) != 3:
                    continue
                for z, p in test(s, q, old_p):
                    kept.append([fmt(s), fmt(q), fmt(old_p), z, p])
            record[key] = sorted(kept)
        ledger.append(record)
    output = {'format': 'pro95-original-eR-source-ledger-v1',
              'input_sha256': INPUT_SHA256, 'records': ledger}
    out = (json.dumps(output, separators=(',', ':')) + '\n').encode()
    (HERE / 'source_filter_ledger.json').write_bytes(out)
    (HERE / 'source_filter_ledger.json.gz.b64').write_bytes(
        base64.encodebytes(gzip.compress(out, mtime=0)))
    print('Input: 230 proved necessary signed supports; both books triangular in every record.')
    for key in ('sourceA', 'sourceB'):
        supports = sum(bool(row[key]) for row in ledger)
        slots = sum(len({tuple(mark[:3]) for mark in row[key]}) for row in ledger)
        marks = sum(len(row[key]) for row in ledger)
        print(key, 'supports', supports, 'physical slots', slots, 'markings', marks)
    joint = [r['index'] for r in ledger if r['sourceA'] and r['sourceB']]
    print('Joint necessary residual:', len(joint))
    print('Complete oriented marked-ledger SHA256:', hashlib.sha256(out).hexdigest())
    assert not joint


if __name__ == '__main__':
    main()
