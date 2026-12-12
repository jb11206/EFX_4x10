# Worksheet 73: nine paid pairs, a triangle and a minimum two-good cover

This is a standalone, non-Lean replay of a single conditional leaf in the four-agent, ten-good proof. At least three actual rows fund an ordinary pair. See [shared proof and exact original inlets](SHARED-PROOF.md) for the hypotheses, hand arguments and meaning of the counts. It is not an unrestricted existence result.

From the checkout root, supply an output directory that does not yet exist:
```sh
python3 -IBS manuscript-drafts/replay-w73-original/replay-w73.py /tmp/new-w73-output 4
```
Requires a POSIX environment, Python 3.12+ with standard-library tar data filters, GNU-compatible sha256sum, and a working C++17 compiler available as g++. No Python packages, solver service, repository history, downloads, or prior receipts are required. The last argument sets 1-8 parallel jobs (default 3). The source and compiler work files are created under the new output and its temporary directory. Do not run Python with optimisations: the original verifiers use assertions.

Expected SHA-256 for `results/W73-summary.json`:
```text
28b5632f75c116795646d41fd0eb38941cbfef927cbef2924027a93a46d6623f
```
A successful replay constructs ten original graph receipts, including two joins over 20 and nine actual-payer roles, then runs the original final physical enumeration. It does not obtain these 29 freshly generated role receipts, the ten final receipts, or the worksheet summary from a cache. Some original archives retain purported expected outputs alongside evidence; only independently regenerated price results can discharge those checks. The original T1/T2 menu checker and its neighbouring T3 counterpart use byte-identical Python comparison semantics: the portable driver substitutes T3's original integer RUP propagation kernel for that loop only. The unmodified original T1/T2 readers were also run separately and gave the same two graph digests. The all-nine payer hand branch reruns all four of its original numerical archives, not an expected-result JSON.

## Where to inspect the evidence

* `BANK.json` orders and authenticates 94 base64 transport files in `parts/`. Their decoded gzip archive is 36,420,824 bytes, SHA-256 `38c260cb2c0fa5432ff50324331c19d74a321322f79c8a0af60bd6d7238f9b3c`.
* `sources/ORIGINAL-FILES.json` lists all 1,758 bank members by release path, original Git blob and released SHA-256. All non-Markdown files are byte-identical to their inventoried originals. Five historical reading notes substitute local references for upstream repository links. `T10-source-selector.json` separately supplies the original T10 geometry selector (Git blob `5e1cbfb2960263b43384faa16ba07768ae2dda62`); it is not a calculated result. The overall worksheet evidence roster is pinned at source revision `7cfa7bdaa38f7f17a2b710761aa8e446a9cd3c91`; the older all-nine-payer evidence is pinned at `7b1fbeac36f64213a939133eb025a614fc9facd1`. Neither original repository is needed to replay.
* `sources/FINAL-WRITTEN-PROOF.md`, `STRUCTURE.md`, `SOURCE-REDUCTIONS.md`, `SEVEN-SPOKE-CORE-BANK-PROOF.md`, `allkey/README.md`, and the continuation folders give the human proof. Historical partial-status statements describe intermediate scopes, not this joined release.
* The two source authorities ledgers are `sources/continuation-2026-12-09-d/T5-TWENTY-IMMUTABLE-AUTHORITIES.json` and `T6-NINE-IMMUTABLE-AUTHORITIES.json` in that same directory. `sources/verification-final/{baseline,authorities}.json` give the expected physical counts and native receipt hashes. Fresh individual stdout/stderr are in `results/logs/`, actual nested author receipts in `results/role-receipts/`, and the ten checked outputs in `results/receipts/`.

This computer-assisted replay checks finite evidence at the unchanged marked price profile, under the stated source and continuation theorems. A hash alone is not a proof. No proof assistant is run or certified.

Optional semantic negative controls, after the positive replay:
```sh
python3 -IBS manuscript-drafts/replay-w73-original/negative-controls.py /tmp/new-w73-output
```
The unchanged original six/two chart verifier must reject an omitted reconstructed physical clause, an altered signed multiplier and a proof without its final empty clause. These are in-memory mutations after the hash boundary; they do not alter the source bank.
