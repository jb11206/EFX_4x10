# Original-price no-K₄: numerical evidence

**Original checks:** The numerical replay passed twice from fresh, bounded extractions on 10 December 2026, once with the archive's own command and once with the independent standalone entry point. The two replay logs and the 325-entry manifest logs agree byte for byte. The command uses Python 3.12 standard library only, no solver or Lean, and no working repository, network, proof cache or prebuilt proof object. A one-byte mutation of the archive was rejected before extraction.

The frozen input is [the 105-chart archive](original-k4-105-exact.tar.xz) (1,904,024 bytes, SHA-256 `3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2`; Git blob `fd362e25136b7b2dfd05c4a7e852ea62a20ad485`). Run the following command from the directory containing [the checker](replay.py). Choose an output directory which does not yet exist.

```sh
python3 -I -S -B replay.py original-k4-105-exact.tar.xz new-check-output
```

| Portfolio | Charts | Exact integer cancellations | Positive-hint RUP steps |
|---|---:|---:|---:|
| Repeated | 10 | 22,992 | 34,703 |
| Single | 5 | 9,962 | 15,413 |
| Common | 15 | 18,488 | 27,129 |
| Distinct, union five | 75 | 2,932 | 6,595 |
| **Total** | **105** | **54,374** | **83,840** |

The entry point checks the frozen archive extent, forbids unsafe/nonregular members, verifies every manifested byte, then regenerates the inequality/physical-word inputs and runs the exact checkers. It verifies group and chart IDs and totals, not just the archive hash or the output exit status. Output `summary.json` SHA-256 is `354082a712bfd30916188e17173135028d90becc2f19e4bfc299abbe38313b87`. The replay log SHA-256 is `e81c32afa0ed60413ebf0c487900b2752b360a486b2c0bca6099f49a5c44e973`.

## How the numerical evidence is used

The [original-price theorem and dispatch](../../frontier-package/original-no-k4/README.md) and [hand arguments](../replay-original-no-k4-hand/README.md) supply the conditions for applying the charts. In particular the existence of the designated one-free source and the argument for two cliques with at least six labels in their union are not numerical checks. No third pair-capable row is assumed. All prices are those at the point of application, not those of a later marker change.

- [Worksheet 54](../replay-w54-complete/README.md) uses the exclusion at the original prices to rule out height seven. The five remaining heights have separate proofs.
- [Worksheet 115](../replay-w115-complete/README.md) uses the exclusion at the genuine bad profile supplied by its marker transfer, before the separate cap-ten and 14–18 arguments.

Both historical references identify the same original hand introduction (Git blob `100977b6a2674f40a173e0f9b26545f56d8e1d80`). The reading edition supplies local references in its place and uses the same 105 numerical charts once. These charts do not prove either whole worksheet.
