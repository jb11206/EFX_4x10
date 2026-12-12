# Worksheet 79: final proof archive and exact reproduction

For all three stages, follow the [worksheet entrance](README.md) and use
`sh replay.sh NEW-OUTPUT-DIRECTORY`. The commands in §1 below reproduce
**only the final stage**, beginning with 150 supports. [The proof](PROOF.md)
and [its audit](FINAL-AUDIT.md) explain the mathematical licences.

## 1. Assemble the final capsule

The archive is saved in this worksheet as sixteen binary parts named
`PRO79-FINAL-ORIGINAL-LEAF.tar.xz.part-00` through
`PRO79-FINAL-ORIGINAL-LEAF.tar.xz.part-15`. Their ordered names, lengths,
SHA-256 hashes and Git blob identifiers are in
[FINAL-ARCHIVE-PARTS.json](FINAL-ARCHIVE-PARTS.json).

From this worksheet directory, run:

```sh
python3 -I -S -B assemble_final_archive.py
tar -xJf PRO79-FINAL-ORIGINAL-LEAF.tar.xz
python3 -I -S -B pro079-final-original-leaf/replay_all.py --out pro079-final-original-leaf-replay
```

The assembly helper verifies every part and the concatenated archive.
It also verifies an already assembled archive instead of overwriting it.
The replay always runs the full pipeline: there is no `--full` flag.
Its output directory must be outside the extracted frozen capsule.
Python 3.10 or later and its standard library are sufficient for the
Python commands. No network, external solver, Lean or GitHub operation is
used by the replay.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Final archive | 3,415,364 | `d48d6aa073bf643a35794d9e6bb1a2c0122cc6221ce951ee6bb102455a8d7c5e` |
| Inner `MANIFEST.json` | 25,795 | `019cdcfa2819aab99adde7c76691edfc203256917ab93a7d0269de1017b12c39` |
| Historical receipt (not supplied) | 5,525 | `8d8e9ad5658532caf27abebb973861ab8d33a2aae7527c965fd75235a036fb7d` |

The inner manifest binds 135 files totalling 14,595,407 bytes. Including
the manifest itself, the capsule contains 136 files totalling 14,621,202
bytes. Generated replay outputs are outside the archive.

## 2. What the full command checks

The wrapper verifies the complete manifest and all twenty supplied
Worksheet 95 Git blob identities before these stages, each under
isolated Python with `-I -S -B`:

1. Reconstruct the necessary-source frontier directly from the pinned
   original 150-book input: 150/13,198 full markings → 142/10,313 → 20/132
   → 11/106. Compare the complete expected ledgers and source lists, run the
   independent bit-mask reconstruction, and check all 106 supplied physical
   source transports.
2. Replay all nineteen frozen v7 source executions using their exact
   rational certificates. Compare all 38 decoded result/certificate artifacts,
   and their complete ledgers and summaries. This pass closes fifteen
   representatives and retains exactly four.
3. Replay the four frozen v8 residual executions. Compare all eight decoded
   result/certificate artifacts, ledgers and summaries. All four close.
4. Run the independent final-source checker on the freshly reproduced v7/v8
   outputs. It reconstructs the original-price premises and physical inference
   history without importing a producer, regenerates every required literal
   head, and verifies exact rational receipt membership and cancellation.
5. Run the independent original-cold transport checker. It binds the frozen
   source cold facts to the original stock ledger at each actual active
   observer separately, then checks every physical transport.
6. Require the fresh independent receipts to equal the previously approved
   receipts, and validate the entire frozen manifest again after execution.

The exact producer replays use 13,999 v7 plus 3,101 v8 per-case rational
receipts, for 17,100 total. These include the four earlier v7 attempts later
closed by v8; they are not claimed to be globally distinct certificates.
The accepted final nineteen proofs have their own independently checked
receipt-use counts, reported below.

The v8 runner reads its frozen v7 sibling directory. The wrapper first
proves that the freshly replayed v7 results and receipts equal that inlet.
Gzip artifacts are compared as complete decoded JSON objects, so differences
in compression metadata cannot replace a mathematical comparison. The cold
integration checker uses frozen compressed files for stable file hashes
after their decoded contents have been reproduced.

## 3. Historical execution of the original archive

The original audit reports a completed replay with status
`COMPLETE_FINAL_ORIGINAL150_TO_CLOSURE_REPLAY_PASSED`. Its separate
receipt is cited by digest only in §1. The reader uses the original inputs,
not that receipt. The source locators and their checksums have since
changed; the historical result is not a fresh run of this edition.

| Obligation | Verified result |
|---|---|
| Final signed supports closed | 11 |
| Preferred representative sources closed | 19 |
| Complete marked sources in the chosen families | 40 |
| Physical source transports over both families | 106 |
| Fixed actual-observer cold-set equalities | 212 |
| Individual transported cold triples | 6,872 |
| Frozen source records matched to the original cold ledger | 23 |
| Decoded v7/v8 artifacts reproduced | 46, plus ledgers and summaries |
| Literal physical comparisons in the independent final proof | 27,130 |
| Recorded physical derivations independently checked | 1,847 |
| Available rational receipts algebraically checked | 13,946 |
| Contextual exact-receipt uses checked | 15,466 |
| Final proof terminals | 11 row contradictions, 4 complete appends, 1 complete recut, 3 conditional keeper exits |
| Frozen source manifest after execution | Unchanged |

The independent source receipt equals
[final-source-independent-check.json](final-receipts/final-source-independent-check.json),
SHA-256 `d7086da9b095854f6f3ed2106fcbce0f436970aa8e0f45521d05015cd181c2a4`.
The independent cold integration receipt equals
[original-cold-transport-check.json](final-receipts/original-cold-transport-check.json),
SHA-256 `79a73bbc80efd9dc557b7286afd0770f93a446d567291395fd30c89a46b65553`.

## 4. Capsule layout

`frontier/` contains the complete approved original150-to-eleven package,
including its own manifest, original input, accepted upstream provenance,
hand licences, independent tests, complete expected frontiers and explicit
transport maps. Its generated output directory is omitted.

`source-root/` retains the exact repository-shaped layout required by the
frozen source engines: `inputs/pro79-strong/`, `continuation79/exact/`,
`continuation79/source_audit/`, `strategy79/continuation2/`, and
`strategy79/pro103-transfer/full/`. The v7/v8 source files and rational
receipts are unchanged. The original stock ledger is included.

`integration/` contains the independent original-observer cold-transport
checker. `expected/` contains the accepted independent and exact-replay
receipts. `replay_all.py` gives the full isolated command sequence.

The worksheet [proof](PROOF.md) has reader-edition SHA-256
`0c61ee5158de7bd8623ac2f4bf843d72b3a3e1c391e1e2d7486a3d0f2cf7575a`. The archive and worksheet
have distinct roles: its internal README is not the worksheet theorem.

## 5. Earlier checked entrance and immutable dependencies

The full proof builds on the previously saved exhaustive original-leaf
entrance. The final capsule starts at its exact 150-support output; it
does not claim to rerun the earlier census implicitly. The two earlier stages are supplied here with their reader-edition
part lists and replay instructions:

| Capsule | SHA-256 | Reproduction document |
|---|---|---|
| `PRO79-SOURCE-CONTINUATION.tgz` | `734507ea6949457e744eb4c9abd019f1f36f698a868944d8babef5d8a49fa8c2` | [REPLAY.md](REPLAY.md) |
| `PRO79-STOCK-COLD-TRANSFER.tgz` | `ea9b928db512eb060428c5d57573b8e5849d5588e8a81b0d2dbba8e589f08800` | [STOCK-COLD-TRANSFER.md](STOCK-COLD-TRANSFER.md) |

Those standard-library replays previously passed their complete census,
exact row/paired-source, stock-cold and full-list comparisons. Their output
is identified by the digest below.

The exact original150 input has SHA-256
`884d11d40f0ab05d96100dc30133f6df1d1d08358dbf60c1dd00725cb4a04a69`.
The stock ledger has compressed SHA-256
`e4ed952cbb4da7ed94aef259e8b6f5a599c9ae51cc8a3ef0a0dd9b0195ff6f49`
and uncompressed SHA-256
`9bb4e1dfc4c7f91aee3bc07be1e501288bdbf97928809870e8dc6dab70a70eb6`.
The final eleven-source input and full orbit map have respective SHA-256
hashes
`6f122c2c857a3c6cd417a8063bb9ab57bdbc392600c08d400ccc3978f1fc5f86`
and
`9071130ccf6aef5f1a7fcc2f709fe5b180ba75a6f351f9c79651ba9f01f83845`.

The twenty Worksheet 95 files have a [separate scope audit](source-licences/PRO095-SOURCE-PRIORITY-AND-NARROW-AUDIT.md).
The archive checks all twenty reader IDs; its provenance record distinguishes
seventeen unchanged files and three editorial copies. Only the count-free hand statements and source tests
licensed in the transfer audit enter this proof. No twelve-edge census
or twelve-edge final contradiction is imported into the ten-edge case.

The mathematical entrance, source-priority compatibility and hand-rule
soundness are part of the proof and its audits. Replay of finite counts
alone is not used as a substitute for those licences. Together these
saved components cover the original worksheet statement completely.

## Reading the historical extracts

The archives contain extracts, not complete copies of the neighbouring
worksheets. Some historical references in the preserved Worksheet 95 and
103 inputs refer to items outside those extracts. They are not local replay
instructions. Use the [Worksheet 3 source](../replay-w3-complete/README.md),
[original no-K4 proof](../replay-original-no-k4-hand/README.md),
[case licences](../../frontier-package/original-no-k4/CASE-LICENCES.md)
and [Worksheet 103 transfer](../replay-w103-complete/README.md).
The first archive includes the Worksheet 80 argument at `inputs/pro80/PROOF.md`
and the Worksheet 95 width and transfer arguments under `inputs/pro95/`.
The final archive uses only the statements identified in the
[Worksheet 95 licence](source-licences/PRO095-SOURCE-PRIORITY-AND-NARROW-AUDIT.md).
