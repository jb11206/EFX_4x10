# Reusing 505 original height-four checks

This evidence answers one question: **which conclusions of the earlier calculation survive the change of source packaging?** All 505 original cases do. For 417 of them the numerical result keeps its original hash. For the other 88 only the input fingerprint printed in the result changes. This is not a claim that the proposed download has run.

| Original cases | Why the earlier result applies | Rule for the candidate output |
| ---: | --- | --- |
| 395 in 307 units | Every unit-specific input, checker, scope record and original allocation list is byte-identical. The 22 shared mathematical inputs and indexing operands also agree. | Keep the recorded result hash. |
| 22 in 9 units | The nominated labelled census, physical checker and literal-deletion result are unchanged. Only the outer identification of the source changes. | Keep the recorded physical result hash. |
| 88 in 66 units | The mathematical certificate fields, labelled owner words and RUP hints are unchanged. The two operative checker variants keep their price, physical-deletion and RUP routines. Their source check now authenticates the two original physical modules by content. | Start with the recorded numerical output. Replace its one old input fingerprint with the candidate fingerprint. Every other output byte must agree. The resulting hash is an **expectation**, not a fresh observation. |

An original here is a sorted four-mask key of height four. The three rows are disjoint. A shared input or a second use of a certificate is not an additional original. The separate height-five q08 target calculation contributes **zero** to this count.

## Check the evidence

From this folder, using Python 3 and no additional packages:

    python3 -ISB check.py --controls

The checker verifies all 382 recipes, the 505 original keys, their scope split, 1,937 logical operand positions and all 66 byte-level output translations. It tests that changing an input, using an obsolete comparison hash, including q08 or claiming a fresh download result is refused. It uses no network and writes no files.

- **index.json** fixes the two archive identities, source registry, expected counts and evidence-file hashes.
- **operands.json** records the SHA-256 at each paired logical position. One value means the original and candidate bytes have the same hash. A pair gives the original and candidate hash in that order. Positions distinguish roles even when identical bytes are reused.
- **recipes.jsonl** has one record per unit. Its original keys, zero-based selected case, operand positions, original observed result hash and candidate comparison hash form the reuse recipe.
- **recorded-signed-text.jsonl** contains the 66 original numerical output texts, not invented candidate outputs. One historical checker printed an extra false field; the evidence preserves that field and its byte ordering.

This folder checks the comparison evidence. It does not contain the full price inputs or prove that arbitrary unseen files are equal to the recorded hashes. The underlying byte comparison used the original accepted input and the exact proposed replacement. Reuse requires those same input identities, the same labelled cases and the same physical-module resolution. A different hint, extra omitted literal deletion, altered checker rule or unrecognised source must not inherit the result.

## Checking the supplied archive

The [component](../replay-w54-h4-a-guarded-505/README.md) supplies 102 parts.
Its [part list](../replay-w54-h4-a-guarded-505/PARTS.json) has the digest
recorded in `index.json`. Joining the files in numerical order must give
**32,558,540 bytes**, SHA-256
`4aafd939b48d5d090472d50c18694093af2be1122d7dde8409eed6415433b8a8`.
The comparison above concerns the earlier calculation. Matching the parts
or the joined archive is not a fresh check of 505 price cases.
