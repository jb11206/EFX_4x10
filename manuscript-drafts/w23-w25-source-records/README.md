# Worksheets 23–25: identify the source records

The [scope register](../replay-w129-scope-register/fixed-original-scopes.json) points all three worksheets to [the same double-star package](../replay-w23-w25/README.md). The [five-edge dispatch](../replay-w4-neutral-reading/proof/DISPATCH.md) distinguishes the cases by the **actual payer of the centre edge**. The following table locates the corresponding stored records. Each entry before the last column is “source cells / cells left after that stage”.

| Centre-edge payers | Worksheet and hand chapter | Large-side source | Small-side source | Paired sources | Final four-row records |
|---|---|---:|---:|---:|---:|
| Large side only (A) | 23: `hand/W23.md` | 26 / 3 | 152 / 11 | 158 / 15 | 15 |
| Both (AB) | 24: `hand/W24.md` | 39 / 4 | 137 / 5 | 114 / 45 | 45 |
| Small side only (B) | 25: `hand/W25.md` | 39 / 3 | 124 / 0 | Not needed | None |

**Physical labels.** The common chapter gives the shape as `04 15 25 35 45`; the checker uses `37 48 58 68 78`. One exact conversion adds 3 modulo 9 to each ordinary label and fixes the favourite. It sends centre edge 45 to 78, preserves large-side A and small-side B, and applies to the *same goods in both witnesses*. It does not identify two independently numbered source records or assume that their pairless keepers coincide.

**Where the records are.** Inside the package, the hand chapters accompany `hand/COMMON.md`. The nested `evidence/unbalanced-double-star-evidence.tgz` holds the three `unbalanced-{forward,reverse,paired}-bills.json.gz` tables and the terminal `four_bills/*.json.gz` files. [The record index](records.json) names and fingerprints every final file by worksheet. The 15 and 45 lists match the *actual paired source keys*, including both prescribed witnesses and the same-keeper flag, not merely the totals. They contain 490 and 1,980 owner-map entries respectively. Do not give W25 an empty final proof: its small-side source is discharged at the earlier 124-cell layer. Nor does a generic link to all 60 files establish W23 or W24.

These are stored-source identities, not a fresh arithmetic run. The original-price implications still require their hand arguments, the genuine W3 source at the unchanged marker, the W2 four-funded exit and the appropriate native checks.
