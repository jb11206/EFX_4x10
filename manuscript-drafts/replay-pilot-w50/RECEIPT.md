# Worksheet 50: eleven seven-pair shapes

**Scope.** The [whole-worksheet argument](WHOLE-INLET.md) excludes the triangle-free nonstar case with seven funded pairs and at least three genuinely active rows. It does not settle the other seven-pair cases by itself.

The [original written reduction](../../01-funded-receipts-extension/pro-prompts/pro-prompt-050/PROOF-READING.md) shows that each paid book is a star, no three disjoint paid pairs can occur in the bad profile, the graph is bipartite, and a two-good cover exists. The separate graph checker enumerates the cover parameters on nine labelled ordinary goods including isolates, canonicalises the resulting graphs, and confirms exactly eleven distinct physical representatives. It also detects the one familiar alias: the private (0,5) one-shared shape is the adjacent (1,5) shape under a different choice of cover. The written transport fixes the exceptional good h and moves all ordinary prices, owners, packets and literal EFX deletions consistently.

The exact checkers then verify the original candidate books, appointed source choices and price certificates at their stated licences. They do not infer the genuine attained-source theorem, safe lowering or receipt-retention/insertion lemmas from empty clauses. These hypotheses and the transfers remain in the [source lemmas](../../01-funded-receipts-extension/pro-prompts/pro-prompt-050/SOURCE-LEMMAS-READING.md). No exact replay result is used to silently change prices or choose the same owner in two unrelated source assignments.

## Reproduce

From the directory containing this file, use Python 3.12 with assertions enabled, sh, Bash, tar with gzip and xz support, and sha256sum. Use a temporary directory outside the source tree. The [assembler](assemble.py) checks the length and Git blob identity of each of the 149 supplied parts against [the reader manifest](FROZEN-INPUTS.json). The [graph checker](check_graph_cover.py) and [replay program](replay.py) use the same eleven physical keys. No repository checkout, solver or network access is required.

```sh
set -eu
work=$(mktemp -d)
python3 -I -S -B assemble.py frozen-parts "$work/archives"
python3 -I -S -B check_graph_cover.py
python3 -I -S -B replay.py "$work/archives" "$work/results"
```

The expected last line is `PASS all eleven recorded W50 graph authorities at their stated mathematical inlets`. Keep the eight logs and `summary.json` in the results directory. A run restricted by `--only` does not check the full worksheet.

## Reader archive identities

| Group | Archive | Parts | Physical graphs | SHA-256 |
|---|---|---:|---:|---|
| A15 | `A15.tar.xz` | 12 | 1 | `22b65e29b2dbac9428a8acc40cf0e5774a19335e4bd658a69cd35b7cdb42a7ea` |
| A24 | `A24.tar.xz` | 6 | 1 | `ae6edae92d2e3ee074a46821fe0dca23b622e83b4ec98b4581e786342c0368d4` |
| A33 | `A33.tar.xz` | 1 | 1 | `7723ef3539b666711993190451a6a4acce52f5f44c37aed339534d0d1cbfd067` |
| I14 | `I14.tgz` | 7 | 1 | `fd2b487a4ad144c87a32dcc1f6ac3cd3720677828e69517f3b01f99d28799ce4` |
| I12 | `I12.tgz` | 4 | 1 | `d3877ce08ab4df889ada13ec1e8751131f922789a47f1705ae4ff1656306694c` |
| I23-N | `I23-N.tar.xz` | 2 | 2 | `8a7a3f845434e97ad1ece35bd02643a3e384de0dd992f2f125bfdf7e4c202c90` |
| I01 | `I01-outer.tar.xz` | 63 | 1 | `edf358aa3de0a2d26dd3f2306c47e195b1a442c28929d7e8d01498bcafd887c3` |
| D | `D-outer.tar.xz` | 54 | 3 | `b24a6e2d22bd4d3c8f8893f492b1d7e054f3b2f94c12b4a50d198c78ef932985` |

See the [graph-to-source record](../../01-funded-receipts-extension/pro-prompts/pro-prompt-050/VERIFICATION-READING.md) for the actual graph keys and licences.

## Earlier run and documentary reissue

The original run on 10 December 2026 passed all eight groups from a standalone directory. It also rejected a one-byte change to A33 before executing its checker. The [original summary](W50-CLEAN-SUMMARY.json) and [original part list](FROZEN-INPUTS-ORIGINAL.json) document that run; neither is used as a replacement for the supplied inputs. The summary is not a claim to have rerun the edited materials.

The [crosswalk](ARCHIVE-CROSSWALK.json) records both sets of archive hashes. Five groups retain their exact compressed bytes. In I23-N, a location in a note now names the supplied `library/` directory. In D and I01, only the members selected by the original replay program are supplied. Twenty source references now name [Worksheet 3](../replay-w3-complete/W3.tar.xz), `PROOF.md`, “Exactly what the later graph split receives”. These are the same designated one-free sources at the actual attained upper marker. They are not supplied by the graph computation itself.

Of 5,327 selected files inside the archives, 5,274 are byte-for-byte unchanged. The 21 citation edits entail 30 updated checksum lists, one column of archive digests and one digest literal in the inner driver. No calculation, graph key, price, certificate, guard or acceptance condition is changed. The two outer programs change only the pinned checksums. The output logs are run-specific, not equality targets for a different distribution.
