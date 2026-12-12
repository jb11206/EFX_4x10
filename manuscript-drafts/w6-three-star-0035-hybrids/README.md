# W6 · Three-star 0035 · The ten hybrid cards

**All ten historical price results are retained.** The two original checker files and ten original certificates match, byte for byte, both the independently pinned author archive and the inputs restored for the successful native run. The [saved stdout](evidence/original-ten.stdout) contains ten ordered lines from one completed process. The earlier driver rejected nonzero exit before saving those lines. Each raw line also matches its card’s certificate, physical role and the written original table. No numerical input changed; no card was rerun for this reading edition. The [receipt](evidence/RETAINED.json) lists every source and output digest.

**Written licence.** At the selected upper marker, W pays px and pr and A pays py and pr, with the other two rows pairless. Start with the complete-or-actual-half-or-failed-cut argument in the separate failed-cut reader, not a triangle or another signed book. Its earned failed cut rules out the unique blocked reverse append. In a bad input the two independent nominations must therefore supply actual halves with distinct pairless authors. The [four-overlap argument](hand/PRO05-PRIVATE-ADJACENT-HYBRID-OVERLAPS.md) supplies only its written component; [the 0035-specific join](hand/HYBRID-JOIN.md) restores the genuine shared payment pr, the physical placements of r, cold refunds and the guard-lift conditions. A general adjacent-pair certificate is not used in place of these cards. This conditional reading record is **not whole W6**, and it is not a new uninterrupted eleven-card run.

| ID | Overlap | Actual shared leaf r | Candidate clauses / used / integer bills / positive RUP |
|---:|---|---|---|
| 0 | disjoint | a | 3263 / 87 / 214 / 241 |
| 1 | one common; disjoint pads | b | 3287 / 95 / 275 / 342 |
| 2 | one common; shared pad | a | 3311 / 105 / 232 / 289 |
| 3 | one common; shared pad | b | 3314 / 37 / 25 / 27 |
| 4 | one common; shared pad | c | 3310 / 37 / 25 / 27 |
| 5 | one common; shared pad | f | 3317 / 39 / 27 / 28 |
| 6 | two common; shared pad | a | 3307 / 181 / 748 / 921 |
| 7 | two common; shared pad | c | 3310 / 4 / 1 / 1 |
| 8 | two common; shared pad | e | 3313 / 144 / 557 / 637 |
| 9 | two common; shared pad | f | 3305 / 38 / 25 / 27 |

The six exterior letters refer to the actual two-source table, not to the failed-cut card’s labels. In particular, cards 3 and 4 have equal count triples but different r, different certificate bytes and different output lines. The [typed roster](ROLES.json) preserves the two pure trios, both pads, and both omitted atoms for each of the ten.

## Verify the retained evidence without repeating arithmetic

Set `F` to the separate **W6 0035 failed-cut reader directory** containing its hand, original sources and observed result. From this directory:

```sh
python3 -IBS check-hybrids.py --failed-cut "$F" retain
```

This checks all sources and both written branch connectors, then matches exact historical output for each card. It does **not** rerun a card. `bind` checks the source side only. Neither mode calls a solver or network service.

## Optional independent replay

A reader who wants to recalculate may use the unmodified standard-library original from this directory: `python3 -IBS source/star-hybrid-replay.py` runs all ten and prints the original ten lines. This command does not enforce a hardware limit. The following Linux alternative checks just **one** selected card with 128 MiB hard address space, one available CPU, no socket, and an outer wall limit of 27 seconds. It requires Python 3.12+, Bubblewrap, libseccomp, `taskset`, `prlimit` and `timeout`.

For the example, `CPU` is one member of the process’s allowed CPU set; `OUT` is an existing empty directory outside either reader. `LOCK_FILE` and `LOCK_DIR` are an existing regular file and directory respectively, shared by competing jobs. The names are chosen by the reader. This optional harness requires at least 4,800 MiB system memory available and 600 MiB free durable space at admission; these are cooperative guard thresholds, not this card’s measured memory or disk requirements.

```sh
K=0
taskset -c "$CPU" nice -n 19 timeout -k 1s 27s prlimit --as=134217728:134217728 --core=0:0 -- \
  python3 -IBS check-hybrids.py --failed-cut "$F" card "$K" "$OUT/card-$K" \
  --lock "$LOCK_FILE" --lock "$LOCK_DIR"
```

The output directory for the card must not exist. The isolated child sees only its two original numerical checker files, its own original certificate and the system runtime. It verifies the original physical rooms and shared leaf before calling the unmodified numerical test. The certificate roster, native exit, actual stdout, empty stderr and final empty rule must match. After **ten newly run** checks, `python3 -IBS check-hybrids.py --failed-cut "$F" join "$OUT"` verifies those saved outputs without calling the checker again. Do not put historical stdout in a fresh result directory. For the historical results, use `retain`.
