# Worksheet 79, first stage: exact replay and archive integrity

**Stage 1 of 3.** This capsule reaches 249 records. The
[stock transfer](STOCK-COLD-TRANSFER.md) takes those to 150 and the
[final packet](FINAL-REPLAY.md) handles the remainder.

The saved capsule contains the complete proof-producing scripts, both independent raw structural implementations, the original-source mathematical licences, exact rational cancellation receipts, full ledgers, and the precise remaining source alternatives. It is split into six consecutive binary pieces so each piece is easy to retrieve through the repository reader.

## Reassemble and replay

From this worksheet directory:

```sh
cat PRO79-SOURCE-CONTINUATION.tgz.part-* > PRO79-SOURCE-CONTINUATION.tgz
sha256sum PRO79-SOURCE-CONTINUATION.tgz
tar -xzf PRO79-SOURCE-CONTINUATION.tgz
cd pro079-continuation
python3 -I -S -B replay.py
```

The combined archive is **1,246,268 bytes** with SHA-256:

`734507ea6949457e744eb4c9abd019f1f36f698a868944d8babef5d8a49fa8c2`.

`ARCHIVE-PARTS.json` lists the size and SHA-256 of every part. The capsule's `MANIFEST.sha256` pins every internal proof, script and data file. `replay.py` checks that manifest before doing any replay.

The default command uses only the Python standard library. It rebuilds the exact row systems and both-appointment checks, validates every used rational contradiction against the regenerated inequalities, and compares the entire regenerated ledgers, receipt sets, and residual lists with the saved outputs. It does not merely compare final counts. Python 3.12 was used for the saved replays.

The expected endpoint is:

`PASS: identical partial proof and exact residual: 249 supports, 17067 oriented marks. Whole Pro079 remains open.`

## Full structural regeneration

To reproduce the raw exact-ten, cover-three census using both independent implementations, check every initial physical source list, regenerate all subsequent marked-source gates and reconstruct the arithmetic inlet before the exact replay, run:

```sh
python3 -I -S -B replay.py --full
```

This writes temporary files under `replay-work/`. It requires no network, solver, Lean or GitHub Actions. It reuses the already checked original no-personal-K4 theorem with the explicit hypothesis match in [the original no-K4 hypothesis check](NO-K4-LICENCE-AUDIT.md); it does not rerun that older theorem's separate 105-chart archive.

## What was checked exactly

In the original calculation, the default exact replay and a cold `--full` replay were both completed locally under `python3 -I -S -B`. The full replay independently regenerated the structural inlet and then matched every saved arithmetic file byte-for-byte:

| File in `inputs/pro79-strong` | SHA-256 |
|---|---|
| `v3/ledger.json` | `151359faadb012390dfd6686e3e702d39ff14a5b546729c9b040a3aa9eee5bd6` |
| `v3/survivors.json` | `9d3ec9abbe38ae52b02b42d517316f3f823380019e04a405ce2f457a15231b05` |
| `v3/row_certificates.json` | `03d3697c4b15b1aa82829117fd36528cb9ffd86989a61d6915cabf63ecdec35a` |
| `inputs/pro79-strong/paired/ledger.json` | `25d3905d5fa9bea1e706d30c32dee20737f319e6eae4f106fa29a610fe03cc05` |
| `inputs/pro79-strong/paired/survivors.json` | `a12cb16af768ede6df4940d3ba2b2f08320bfd79ce76f3ca603c1be72247eca9` |
| `paired/row_certificates.json` | `d5c8fc3966d7a091036878c987d26d9ff59045597386d0eb09eb95f21886c3e4` |

There are 4,102 exact V3 receipts and 102 exact paired-source receipts. Each is a nonnegative rational sum of necessary original-price inequalities with exact zero price coefficient vector and positive strict weight. Numerical solver output alone was never accepted. The standard-library replay imports neither SciPy nor NumPy.

## Input for the next stage

Read `inputs/pro79-strong/CONTINUATION.md` and `inputs/pro79-strong/HAND-MANUSCRIPT.md`
inside this archive. The retained alternatives are in
`inputs/pro79-strong/paired/survivors.json`. The joined replay checks
their byte identity with the next stage’s input. None is a counterexample.
