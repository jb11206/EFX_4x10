"""Independent integer-mask check of Pro95's final e=E=R source screen.

This program imports neither the producer nor any earlier checker.  It
consumes only the hash-pinned, independently proved 230-record necessary
support/source catalogue.  Every comparison is a sufficient inequality
at the original prices, as proved in the accompanying final exhaustion
note.  Equal personal degrees are never treated as equal prices.

The implementation uses bit masks for goods and paid pairs, and sorted
degree matching rather than the producer's permutation search.  It
retains the two actual source lists separately on every support.

Standard Python library only: no solver, network, Lean or CI invocation.
"""

from __future__ import annotations

import argparse
import base64
from functools import lru_cache
import gzip
import hashlib
from itertools import combinations
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEFAULT_INPUT = HERE.parent / "finite-source-screen" / "after-cofunded-survivors.json.gz.b64"
INPUT_SHA256 = "515527ff64c41f849aeb11c204562829b83745bfb408794d382db719f264353a"
UNIVERSE = (1 << 9) - 1
PAIRS = tuple(combinations(range(9), 2))
PAIR_VERTICES = tuple((1 << x) | (1 << y) for x, y in PAIRS)
TRIPLES = tuple(sum(1 << x for x in t) for t in combinations(range(9), 3))


def vertices(mask):
    """Increasing vertex identifiers, without any graph-dependent ordering."""
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def packet(value):
    """Decode an input physical packet without identifying any goods."""
    ids = tuple(int(x) for x in value)
    assert len(set(ids)) == len(ids)
    assert all(0 <= x < 9 for x in ids)
    return sum(1 << x for x in ids)


def label(mask):
    return "".join(str(x) for x in vertices(mask))


def deletion_heads(mask):
    return tuple(mask ^ (1 << x) for x in vertices(mask))


class Book:
    def __init__(self, edge_bits):
        assert isinstance(edge_bits, int) and 0 <= edge_bits < (1 << 36)
        self.bits = edge_bits
        self.edges = frozenset(PAIR_VERTICES[i] for i in range(36) if edge_bits & (1 << i))
        self.degrees = tuple(sum(bool(edge & (1 << x)) for edge in self.edges) for x in range(9))

    @lru_cache(maxsize=None)
    def contains_paid_pair(self, goods):
        return any(edge & goods == edge for edge in self.edges)

    def triangle(self):
        return any(all(head in self.edges for head in deletion_heads(t)) for t in TRIPLES)

    @lru_cache(maxsize=None)
    def lower_bound(self, left, right):
        """Sufficient actual value(left) >= value(right), never its converse.

        On distinct original packets every accepted comparison is strict.
        Common physical goods are cancelled first.  Sorted strict-degree
        matching is equivalent to an injective strict-degree matching:
        matching the largest targets to the largest available sources is
        necessary and sufficient for this totally ordered compatibility.
        """
        common = left & right
        left ^= common
        right ^= common
        nl, nr = left.bit_count(), right.bit_count()
        if nl < nr:
            return False
        if nr == 0:
            return True

        source_degrees = sorted((self.degrees[x] for x in vertices(left)), reverse=True)
        target_degrees = sorted((self.degrees[x] for x in vertices(right)), reverse=True)
        if all(x > y for x, y in zip(source_degrees[:nr], target_degrees)):
            return True

        paid_left = self.contains_paid_pair(left)
        if nr == 1 and paid_left:
            return True
        if nr == 2 and paid_left and not self.contains_paid_pair(right):
            return True

        if nl == 3 and nr == 2:
            for extra in vertices(left):
                remainder = left ^ (1 << extra)
                if remainder in self.edges and self.degrees[extra] > min(target_degrees):
                    return True
        return False


class SourceScreen:
    def __init__(self, designated, other):
        self.d = designated
        self.a = other

    @lru_cache(maxsize=None)
    def retained_trio_exit(self, h, old_bank):
        """Two disjoint actually paid pairs retaining the actual C:H."""
        for d_pair in self.d.edges:
            if d_pair & h:
                continue
            for a_pair in self.a.edges:
                if a_pair & (d_pair | h):
                    continue
                if self.a.lower_bound(a_pair, old_bank):
                    return True
                if all(head not in self.a.edges or self.a.lower_bound(a_pair, head)
                       for head in deletion_heads(h)):
                    return True
        return False

    def marks(self, s, q, p):
        """All remaining physical (spare, omitted-old-P-good) marks."""
        assert s.bit_count() == q.bit_count() == p.bit_count() == 3
        assert (s | q | p) == UNIVERSE
        assert not (s & q or s & p or q & p)

        if self.a.lower_bound(q, p):
            return ()

        accepted = []
        for spare in vertices(s):
            z = 1 << spare
            r = s ^ z
            if r not in self.a.edges:
                continue
            if any(self.d.degrees[spare] > self.d.degrees[x] for x in vertices(r)):
                continue
            if any(self.a.degrees[spare] > self.a.degrees[x] for x in vertices(p | r)):
                continue
            if self.a.lower_bound(p, r):
                continue
            if q != r and self.d.lower_bound(q, r):
                continue
            if any(head != r and self.d.lower_bound(head, r) for head in deletion_heads(p | z)):
                continue

            for omitted in vertices(p):
                h = (p ^ (1 << omitted)) | z
                if self.d.contains_paid_pair(UNIVERSE ^ (r | h)):
                    continue
                if self.d.contains_paid_pair(UNIVERSE ^ (r | q)):
                    continue
                if self.retained_trio_exit(h, p):
                    continue
                accepted.append((spare, omitted))
        return tuple(sorted(accepted))


def decode_input(path):
    raw = gzip.decompress(base64.b64decode(path.read_bytes(), validate=False))
    assert hashlib.sha256(raw).hexdigest() == INPUT_SHA256, "Unpinned input catalogue"
    rows = json.loads(raw)
    assert len(rows) == 230
    keys = [(row["A_mask"], row["B_mask"]) for row in rows]
    assert len(set(keys)) == len(keys)
    return rows


def validate_book_text(book, text):
    textual_edges = {packet(edge) for edge in text.split()}
    assert textual_edges == book.edges


def canonical_record(row, orientation, sources):
    return {
        "A_mask": row["A_mask"],
        "B_mask": row["B_mask"],
        "orientation": orientation,
        "sources": sources,
    }


def derive(rows):
    ledger = []
    support_counts = [0, 0]
    slot_counts = [0, 0]
    mark_counts = [0, 0]
    joint = []

    for row in rows:
        books = [Book(row["A_mask"]), Book(row["B_mask"])]
        validate_book_text(books[0], row["A"])
        validate_book_text(books[1], row["B"])
        assert all(book.triangle() for book in books), "A claimed input triangle is absent"
        assert len(books[0].edges | books[1].edges) == 12

        choices = []
        for side, source_key in enumerate(("sourceA", "sourceB")):
            screen = SourceScreen(books[side], books[1 - side])
            survivors = []
            seen_slots = set()
            for source in row[source_key]:
                masks = tuple(packet(part) for part in source)
                sizes = tuple(mask.bit_count() for mask in masks)
                assert sizes in ((3, 3, 3), (4, 3, 2))
                assert (masks[0] | masks[1] | masks[2]) == UNIVERSE
                assert not (masks[0] & masks[1] or masks[0] & masks[2] or masks[1] & masks[2])
                assert masks not in seen_slots
                seen_slots.add(masks)
                if sizes == (4, 3, 2):
                    continue  # The complete width-(3,2,3) hand closure.
                marks = screen.marks(*masks)
                if marks:
                    survivors.append({
                        "slot": [label(mask) for mask in masks],
                        "marks": [[str(z), str(p)] for z, p in marks],
                    })

            survivors.sort(key=lambda item: tuple(item["slot"]))
            choices.append(survivors)
            support_counts[side] += bool(survivors)
            slot_counts[side] += len(survivors)
            mark_counts[side] += sum(len(item["marks"]) for item in survivors)
            ledger.append(canonical_record(row, source_key, survivors))
        if all(choices):
            joint.append([row["A_mask"], row["B_mask"]])

    ledger.sort(key=lambda record: (record["A_mask"], record["B_mask"], record["orientation"]))
    return ledger, {
        "input_supports": len(rows),
        "input_sha256": INPUT_SHA256,
        "support_counts": support_counts,
        "slot_counts": slot_counts,
        "mark_counts": mark_counts,
        "joint_supports": joint,
    }


def canonical_producer(path, input_rows):
    """Decode the producer's different representation, checking every record.

    We compare complete slot/mark lists, including both empty orientations
    on all 230 input supports.  The producer is data here, never imported.
    """
    raw = path.read_bytes()
    data = json.loads(raw)
    assert data["format"] == "pro95-original-eR-source-ledger-v1"
    assert data["input_sha256"] == INPUT_SHA256
    assert len(data["records"]) == len(input_rows)
    result = []
    for index, (record, original) in enumerate(zip(data["records"], input_rows)):
        assert record["index"] == index
        for key in ("A_mask", "B_mask", "A", "B"):
            assert record[key] == original[key]
        for orientation in ("sourceA", "sourceB"):
            grouped = {}
            assert record[orientation] == sorted(record[orientation])
            assert len({tuple(mark) for mark in record[orientation]}) == len(record[orientation])
            for mark in record[orientation]:
                assert len(mark) == 5
                s, q, p, spare, omitted = mark
                assert all(isinstance(part, str) for part in mark)
                assert all(label(packet(part)) == part for part in (s, q, p))
                assert len(spare) == len(omitted) == 1
                assert spare in s and omitted in p
                grouped.setdefault((s, q, p), []).append([spare, omitted])
            sources = [{"slot": list(slot), "marks": sorted(marks)}
                       for slot, marks in sorted(grouped.items())]
            result.append(canonical_record(original, orientation, sources))
    result.sort(key=lambda record: (record["A_mask"], record["B_mask"], record["orientation"]))
    return result, hashlib.sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--compare", type=Path, default=HERE / "source_filter_ledger.json",
                        help="Complete producer ledger to compare; the default is the saved final producer output")
    parser.add_argument("--output", type=Path, default=HERE / "independent-ledger.json")
    args = parser.parse_args()

    rows = decode_input(args.input)
    ledger, summary = derive(rows)
    assert summary["support_counts"] == [10, 6]
    assert summary["slot_counts"] == [26, 6]
    assert summary["mark_counts"] == [52, 10]
    assert not summary["joint_supports"], "A necessary original support survives"
    raw = (json.dumps(ledger, sort_keys=True, separators=(",", ":")) + "\n").encode()
    args.output.write_bytes(raw)
    summary["ledger_sha256"] = hashlib.sha256(raw).hexdigest()

    producer, producer_hash = canonical_producer(args.compare, rows)
    assert producer == ledger, "The complete oriented marked ledgers disagree"
    summary["producer_ledger_sha256"] = producer_hash
    print("PASS: complete producer and independent oriented marked ledgers agree.")
    print(json.dumps(summary, sort_keys=True, indent=2))
    (HERE / "independent-summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    main()
