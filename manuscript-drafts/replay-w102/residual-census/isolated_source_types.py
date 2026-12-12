#!/usr/bin/env python3
"""Exact extraction of isolate-004's two hand-proof source families.

This verifies the frozen source ledger against the independently written
E/H formulas in PROOF.md, including the actual signed books.  The
same-price maximum and literal-head arguments remain in the written proof;
this script neither guesses funding of a tripod nor asserts feasibility.
Only Python's standard library is used.
"""

from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


INPUT = Path(__file__).with_name("dispatch_residuals.json")
EXPECTED = "0500d779eefef65ac5e84c2217399c75b07a6ad5f5a73846bfd6e775f19a7dfe"
I = frozenset(["a", "b"] + ["c" + str(k) for k in range(7)])
HUBS = frozenset(("a", "b"))
X = frozenset(("c3", "c4", "c5"))
Y = frozenset(("c0", "c1", "c2"))
ISOLATE = "c6"


def key(s, v, t):
    assert not (set(s) & set(v) or set(s) & set(t) or set(v) & set(t))
    assert set(s) | set(v) | set(t) == I
    return tuple(tuple(sorted(q)) for q in (s, v, t))


def signed_book(native):
    return frozenset([HUBS] + [frozenset((h, x)) for h in HUBS for x in native])


def families(native, foreign_native):
    foreign = foreign_native | {ISOLATE}
    e_three, e_four, h_four = set(), set(), set()
    for hub in sorted(HUBS):
        other_hub = next(iter(HUBS - {hub}))
        for leaves in combinations(sorted(foreign), 2):
            s = {hub} | set(leaves)
            e_three.add(key(s, I - s - native, native))
        for mate in sorted(foreign_native):
            v = {other_hub, mate}
            e_four.add(key(I - v - native, v, native))
            for leaves in combinations(sorted(foreign - {mate}), 2):
                t = {hub} | set(leaves)
                s = I - v - t
                assert native < s and len(s - native) == 1
                h_four.add(key(s, v, t))
    assert (len(e_three), len(e_four), len(h_four)) == (12, 6, 18)
    assert not (e_three & e_four or e_three & h_four or e_four & h_four)
    return e_three, e_four, h_four


def main():
    raw = INPUT.read_bytes()
    assert sha256(raw).hexdigest() == EXPECTED, "Frozen upstream ledger changed"
    records = {r["id"]: r for r in json.loads(raw)["records"]}
    assert {k for k, r in records.items() if r["retained"]} == {
        "isolate-004", "isolate-010", "isolate-011", "isolate-012", "isolate-013"
    }
    r = records["isolate-004"]
    assert frozenset(map(frozenset, r["row_A_edges"])) == signed_book(X)
    assert frozenset(map(frozenset, r["row_B_edges"])) == signed_book(Y)

    for orientation, native, other_native in ((0, X, Y), (1, Y, X)):
        e3, e4, h = families(native, other_native)
        actual_list = r["all_remaining_sources_A_B"][orientation]
        actual = {key(s["S"], s["V"], s["T"]) for s in actual_list}
        assert len(actual) == len(actual_list) == 36
        assert actual == e3 | e4 | h, (orientation, actual ^ (e3 | e4 | h))
        own, peer = signed_book(native), signed_book(other_native)
        for s, v, t in actual:
            assert all(frozenset(p) not in own for p in combinations(s, 2))
            assert all(frozenset(p) not in own for p in combinations(t, 2))
            if len(v) == 2:
                assert frozenset(v) in peer
        print("orientation " + "AB"[orientation] + ": E-tripod=12 E-pair=6 H=18; entire chart set matched")

    # Reserve-lemma specialization: a three-set containing one of the
    # native mate books is that very native book. All other triples are
    # cold at each inactive row by the proved reserve lemma.
    exterior = I - HUBS
    possible = {frozenset(t) for t in combinations(sorted(exterior), 3) if X <= set(t) or Y <= set(t)}
    assert possible == {X, Y}
    for x in X:
        for y in Y:
            p, q = (X - {x}) | {y}, (Y - {y}) | {x}
            assert p not in possible and q not in possible
            assert p.isdisjoint(q) and p | q == X | Y

    # All append-veto terminals in the mixed E/H case use exterior
    # triples and a core pair. Their literal heads are respectively
    # exterior pairs and ordinary singletons, with no atom omitted.
    union = signed_book(X) | signed_book(Y)
    for native, other_native in ((X, Y), (Y, X)):
        for z in combinations(sorted(native | {ISOLATE}), 3):
            z = frozenset(z)
            assert HUBS.isdisjoint(z) and z.isdisjoint(other_native)
            for packet in (z, other_native):
                for g in packet:
                    head = packet - {g}
                    assert len(head) == 2 and head not in union
            assert all(len(HUBS - {g}) == 1 for g in HUBS)

    print("isolate-004: all 72 oriented charts covered by E/E, E/H, H/E, H/H hand proof")
    print("Input SHA-256: " + EXPECTED)


if __name__ == "__main__":
    main()
