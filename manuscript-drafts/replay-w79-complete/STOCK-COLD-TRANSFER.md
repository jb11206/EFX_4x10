# Worksheet 79: checked funded-tripod continuation to 150 records

**Stage 2 of 3.** This capsule leaves 150 books. The [third stage](FINAL-REPLAY.md) covers them all.

This second capsule follows the first [249-record replay](REPLAY.md). It contains its own byte-identical copy of that 249-record inlet and the complete additional proof ledger. The original source-coverage justification remains in the first capsule and the hand proofs. The [proof audit](FINAL-AUDIT.md) explains how this transfer enters the full argument.

## Retrieve and verify the second capsule

From the worksheet folder, reassemble the ten consecutive binary parts:

```sh
cat PRO79-STOCK-COLD-TRANSFER.tgz.part-* > PRO79-STOCK-COLD-TRANSFER.tgz
sha256sum PRO79-STOCK-COLD-TRANSFER.tgz
tar -xzf PRO79-STOCK-COLD-TRANSFER.tgz
cd pro079-stock-cold-transfer
python3 -I -S -B replay_transfer.py
```

The archive is **2,107,641 bytes**, SHA-256

`ea9b928db512eb060428c5d57573b8e5849d5588e8a81b0d2dbba8e589f08800`.

[STOCK-COLD-ARCHIVE-PARTS.json](STOCK-COLD-ARCHIVE-PARTS.json) pins each part. Internal `SHA256SUMS` pins all 16 proof, script and data files. The isolated combined command was completed on the original package: all manifest entries matched, the complete compressed ledger and residual reproduced byte-for-byte, and the independent report matched exactly. The summary comparison ignores only elapsed run time. The archive includes the independent report in `full/independent-check.json`.

The expected result is 99 new closures and **150 remaining books, 13,198 original marked alternatives and 8,936 projected tuples**, with `whole_pro79_claim: false`. This uses only the Python standard library. No solver, Lean, network or GitHub Actions is used.

After extraction, the authoritative complete remaining data is `full/survivors.json`, specifically its **linearA** and **linearB** fields. Inherited source/marks fields are historical metadata. Its SHA-256 is `884d11d40f0ab05d96100dc30133f6df1d1d08358dbf60c1dd00725cb4a04a69`. Its full signed books are the input of the [final stage](FINAL-REPLAY.md).

The sections below reproduce the capsule's precise proof scope and adapter description. File paths in those sections are relative to the extracted capsule.

---

# Worksheet 79: count-free Pro103 completion transfer

**Scope: stage 2 only.** This isolated supplement applies only the count-free funded-tripod cold inference and literal keeper-append terminals from the newly completed Pro103 proof to the already saved 249-book Pro079 residual. It does not import the thirteen-edge census, change a paid book, reprice a good, or identify independently appointed owners.

The transferred producer reduces **249 necessary support books to 150**, closing 99 of that input. The final 150 books retain **13,198 original marked alternatives**, projecting to **8,936 physical source tuples**. They are necessary signatures, not feasible counterexamples. The prior 249-book capsule and its proofs remain unchanged.

## Pinned inlet and provenance

`input/pro079-paired-249.json` is byte-for-byte the original-price paired survivor file from the saved Pro079 continuation at revision `f9654742b649879ed22a48dead98c0987703035d`.

Its SHA-256 is:

`a12cb16af768ede6df4940d3ba2b2f08320bfd79ce76f3ca603c1be72247eca9`.

The inherited source-coverage obligation is the already checked Pro079 statement: at any hypothetical original bad profile represented by one of these books, each active nominee has an actual source among its own `linearA` or `linearB` list. All prices, actual books and physical labels remain fixed. This supplement uses that inlet and does not rerun or replace the earlier census, exact inequalities, pair-consistency checks or no-K4 dependency.

The six `upstream/` files are copies of the Worksheet 103 completion files (revision `de926c4113fd61d8b79a296b9ad5eb3c81e115e4`), each with one additional final line feed. The original and packaged Git identities are distinguished below. Exact original Git blob identifiers are recorded in `UPSTREAM-PROVENANCE.json`.

The controlling mathematical transfer is [Worksheet 103](../replay-w103-complete/README.md), `PROOF.md`, Sections 4–7, at the cited revision (historical blob `5093323472c7cf2ffba772f29f1492b1b32414d3`). Those sections depend only on actual paid books, the attained source, a genuinely funded old pairless tripod, a genuine wide capture where present, and literal head budgets. They do not use thirteen edges. The relevant source widths and wide-bank affordability were already proved for the present original Pro079 source.

## Exactly what the adapter does

For every original marked alternative it keeps the physical tuple

`(S, T, V, z, actual veto, mode)`.

The nominated old receipt is `S minus {z}`. In short mode B, `S,V,T` are actual tripods and the veto is the genuine opposite-active paid pair in S. In wide mode K, S is a four-set, V is the true opposite bank, T is the true funded pairless tripod, and the veto is a triple in S genuinely funded by that same continuing pairless owner. The adapter verifies the physical partition and these exact widths.

It forgets only additional Pro079 refinements such as the A-veto label and merges identical projected tuples. This weakens the information available to the new checker: no conclusion is obtained from a forgotten refinement. Every actual source still has its projected tuple, and a contradiction proved from that weaker tuple excludes every refinement above it. At the end the adapter filters the original marked alternatives by the surviving tuple, retaining their remaining fields unchanged.

The adapter calls only the upstream `fixed_point` routine. It does **not** call the Pro103 `search` generator or either Pro103 main routine. The 232-book input, thirteen-edge assertions, and thirteen-edge source census are never used.

## Soundness of the transferred deductions

Write A for the current nominee, B for the other active row, K for its actual continuing pairless owner, and D for the other pairless row. The identities of K and D are local to the nomination.

First, a conditional funded-tripod stock certificate retains a real K-funded tripod R, either old T or the actual wide veto. Suppose a physical tripod Z and a genuine opposite paid pair P are disjoint from R and each other. If Z were funded at its prospective active owner and the explicit active head tests succeed, the word

`active_i:Z, active_j:P, K:R, D:h`

would four-fund and satisfy every literal deletion. Its only nonautomatic comparisons are the recorded active owners' pairhead budgets; pairlessness pays all pairheads at K and D, and funding pays the singleton heads of P. Consequently Z is cold whole at the prospective active owner. A proved same-row comparison Z>=Q propagates that whole-cold bound to Q.

For any one hypothetical source tuple, these conclusions remain conditional on that tuple being the actual source. The routine first **intersects** its cold consequences over every surviving tuple of one nominated family. Only then is a bound unconditional at that nominee's actual source. It combines deductions from the two families by **union** because both are now numerical facts at the same actual prices. It never unions conditional facts as though every source were actual, and it never takes an intersection over an empty family.

Second, the complete append terminal retains the actual old nominated U, the actual opposite V, and gives the actual spare z to the actual continuing K:T:

`A:U, B:V, K:T+z, D:h`.

Only the four literal triple heads of T+z need new outsider budgets. The ledger records a certificate for A, B and D at each such physical head. A's certificate is an eligible-improvement contradiction retaining true K:actual-veto and B:V; B's is a funded-stock contradiction or an unconditional whole-cold bound; D's is a literal four-funded stock contradiction. The original source budgets and the proved wide cap supply the stated old T or S head comparisons. K gains z and preserves its own outgoing comparisons. When all twelve new outsider head budgets are proved, this word is complete literal EFX.

The remaining transferred terminal used here is an actual funded old peer tripod that belongs to the unconditional cold set at its own active owner. That is a direct contradiction of the old source's genuine funding.

Every tuple deletion is therefore justified by a contradiction at the same actual prices or a concrete complete/four-funded literal allocation. The physical labels and every deletion remain explicit. No claim that a surviving source is numerically attainable is made.

## Result and denominator discipline

| Quantity | Count |
|---|---:|
| Input support books | 249 |
| Initial projected oriented source tuples | 12,313 |
| Newly excluded input books | 99 |
| Remaining support books | 150 |
| Remaining original marked alternatives on those 150 books | 13,198 |
| Remaining projected tuples on those 150 books | 8,936 |
| Deleted tuples by complete append to the actual keeper | 2,835 |
| Deleted tuples by actual funded-peer/cold contradiction | 296 |

The raw fixed-point state contains 9,182 tuples when one-sided remnants of already closed books are included. Of these, 246 belong to books whose other nomination is empty. They are not part of the 150-book residual. The replay summary reports both quantities explicitly.

The uncompressed complete transfer ledger has SHA-256:

`9bb4e1dfc4c7f91aee3bc07be1e501288bdbf97928809870e8dc6dab70a70eb6`.

The ledger names every source, every universal cold fact with a certificate for every source in its supplying family, every discarded source and its terminal, and every remaining projected tuple. The residual JSON retains the full original marked alternatives for the surviving books.

## Isolated reproduction

From this supplement directory, run:

```sh
python3 -I -S -B replay_transfer.py
```

This verifies the file manifest when present, reproduces the entire ledger and residual in a temporary directory, requires both complete files to match the delivered bytes, compares every summary field apart from elapsed time, and runs the independent integer-mask certificate checker on the reproduced files. It requires the complete independent report to match the delivered acceptance report. It invokes only standard-library Python in the current process; no subprocess or upstream Pro103 main routine is executed.

For separate producer and checker runs with persistent outputs, use:

```sh
python3 -I -S -B transfer.py input/pro079-paired-249.json --out reproduced
python3 -I -S -B check_transfer.py input/pro079-paired-249.json reproduced/ledger.json.gz reproduced/survivors.json --out rechecked.json
```

The adapter asserts the pinned input digest and the 249-record denominator before doing any work. It writes the complete compressed ledger, exact surviving marked records, and a summary to the chosen new output directory. It does not modify the input or the earlier Pro079 capsule. Timing in the summary is informational; the ledger and residual are deterministic. An isolated second run reproduced both complete output files byte for byte.

The unchanged upstream independent integer-mask routines are available under `upstream/`. The separately adapted transfer checker validates the actual input projection and each finite proof receipt without importing the producer, rather than importing Pro103's thirteen-edge source census. Its passing report is `full/independent-check.json`. It independently matched all 498 projected input families, checked 24,268 universal cold facts and 492,823 conditional fact certificates, and checked all 34,020 new keeper-head observer budgets.

No numerical solver, Lean or network operation is invoked by the replay. No GitHub Actions are triggered.

## Precise remaining task

Continue from the 150 books in the reproduced `survivors.json`, using their 13,198 retained original marked alternatives. These pass this particular count-free cold/append fixed point; that is the exact limitation of the result. A further argument must contradict all compatible remaining genuine source choices or exhibit a literal terminal for them. This supplement does not close worksheet 079 or the unrestricted four-agent theorem.
