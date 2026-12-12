# Worksheet 95 final exact source certificate

Read `../../FINAL-SOURCE-CERTIFICATE.md` for the complete original-price
source-to-filter proof. The final theorem uses the proved chain
4,563 → 503 → 230 → 0. No former 141-record diagnostic, SMT answer,
shifted marker or surrogate source is a dependency.

Run from this directory:

```sh
python3 -I -S -B source_filter.py
python3 -I -S -B independent_check.py
```

The producer reads the hash-pinned proved compressed 230-record input
in the adjacent `finite-source-screen` folder. Every remaining physical
source is marked by `[S,Q,P_old,z,p_omitted]`; its actual deficient pair
is R=S\{z}, and its actual mixed continuing-inactive veto is
H=P_old\{p_omitted}+z. The two nominee lists remain separate throughout.

The independent checker imports no producer or earlier checker. It
uses integer vertex/edge masks and sorted-degree matching, compares
both **complete marked source lists on every one of the 230 records**,
and checks the exact input and output hashes.

Expected result:

| Orientation | Nonempty support lists | Physical source slots | Marks |
|---|---:|---:|---:|
| `sourceA` | 10 | 26 | 52 |
| `sourceB` | 6 | 6 | 10 |
| **Both lists nonempty** | **0** | — | — |

The two complete ledgers use different representations and therefore
have different byte hashes. The independent checker canonicalizes the
producer's representation before comparing every entry. The zero joint
residual proves that no original support can supply both genuine
separately appointed sources.

Both scripts use only the Python standard library. The [independent summary](independent-summary.json) and [producer summary](summary.json)
record hashes and counts. For the catalogue, 503-record comparison and
cofunded filter, see the [complete sequence](../../EDITION.md).
