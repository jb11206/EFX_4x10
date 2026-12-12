# Worksheet 9: whole original eighteen-edge case

Read the [eighteen-edge proof](../../01-funded-receipts-extension/pro-prompts/pro-prompt-009/PROOF.md) at the actual selected marker. The split is by actual activity and then by the existence of a physical three-cover. Every numerical exclusion requires its stated hand hypotheses. The counts below are records from the original checks, not a new run of this edition.

## Exactly two active rows

Use the [actual-source theorem](../../01-funded-receipts-extension/pro-prompts/pro-prompt-009/TWO-ACTIVE-PROOF.md) and [independent proof](../../01-funded-receipts-extension/pro-prompts/pro-prompt-009/verification/independent-proof-audit.md). In a writable copy of the directory containing the first document, run both commands with Python 3. The set-based program writes two JSON files next to its script.

```sh
python3 -IBS verification/verify_two_active.py
python3 -IBS verification/verify_two_active_independent.py
```

Both methods exclude all 82,481 necessary support pairs, not necessarily realisable markets. Each pair fails an actual source requirement in at least one designated orientation. Compare the [recorded set totals](../../01-funded-receipts-extension/pro-prompts/pro-prompt-009/verification/two_active_independent_summary.json) and the aggregate hashes in the theorem, not elapsed time.

## At least three active rows

Without a three-cover, use the [separate no-three-cover hand and numerical evidence](../replay-upper-no-cover/README.md). With a three-cover use the [colour reduction](../../01-funded-receipts-extension/pro-prompts/pro-prompt-009/pro9-covered-audit.md). The four parts are:

1. **All-core.** Use the first archive below, including its hand reductions and eight calculation archives.
2. **Anchored mixed.** Use the [five anchored hand arguments](../../01-funded-receipts-extension/pro-prompts/pro-prompt-009/anchored/README.md).
3. **Unanchored, missing spoke.** Use the second archive **and** the [exact-room addendum in §6 of the mixed proof](../../01-funded-receipts-extension/pro-prompts/pro-prompt-009/pro9-mixed-audit.md).
4. **Unanchored, both spokes present.** Use the third archive and the same mixed proof.

## Files for the covered case

Join `w9-exact-packs.part00` through `w9-exact-packs.part04` in order. Check the 1,672,600 bytes against SHA-256 `aadf8aa6e2029810f594d132e74337fe31ad9b51fe5c0e3bd08c0c91b9afbdf2`. Extract this xz-compressed tar in an empty directory. Check each resulting file against the table before unpacking it. Run commands inside the named top-level directory of each unpacked file; no solver or Lean is required.

| Archive | SHA-256 in this edition |
|:--|:--|
| `exact18-all-core-standalone-20261204.tgz` | `dbbcae1a72d3ce0ebfeea17738e891e79de01ee3663306a78361f75b40c88b1e` |
| `mixed18-missing-x-hand.tgz` | `a98faa7797440de46f694f28d0ee9cd67c15ad3fe5444711a8a35f1e375a5b94` |
| `mixed18-both-present.tgz` | `cd985b9e57d5690432f943b881a0764bd90c787e440dfd85c942f9779012baa4` |

- `exact18-all-core-standalone`: `python3 -IBS replay.py`. The manifest covers 67 files. Expected total: 41 charts, 599 physical words, 21,230 integer cancellations and 27,654 RUP steps.
- `mixed18-missing-x-hand`: `sha256sum -c SHA256SUMS` (14 files). This checks file identities only.
- `mixed18-both-present`: `sha256sum -c SHA256SUMS` (48 files), then `(cd missing-x-hand && sha256sum -c SHA256SUMS)` and `python3 -BS exact/check423.py` (six width-four charts). Run the last command **without** `-I`; the checker imports its local siblings.

## Common hypotheses and local references

- **W2**: [completion from four funded receipts](../replay-w2-neutral-reading/README.md).
- **W3**: [mixed case, genuine selected marker, omissions and one-free maxima](../replay-w3-complete/README.md). The appointed sources need not share owners.
- **No-K₄**: [physical hypothesis](../replay-original-no-k4-hand/README.md) and [arithmetic](../replay-shared-no-k4/RECEIPT.md). **Cap ten**: [hand proof](../replay-shared-cap-ten/HAND-LICENCE.md) and [arithmetic](../replay-shared-cap-ten/RECEIPT.md).
- **Marker lift**: the [robust stock proof](../../analytical-continuation/robust-two-pair-stock-capped-residual.md) includes the literal head exchange. It also identifies the [retaining pair](../../analytical-continuation/common-favorite-top-three.md) and [capped three-agent case](../../analytical-continuation/three-agents-eight-goods-with-capped-initial-receipts.md).

## Edition record

The [change register](EDITION-CHANGES.json) gives the original and current archive identities. The original joined archive was `c6bdedfa10423a61541a2e1642281b881193603fd87e861b3619e170e2f1be9b`. Across the three packs and their contents, only references and editorial matter in 21 Markdown files, their manifests, the repacked containers and one archive length and hash in `replay.py` differ. The underlying chart programs, numerical inputs and expected results are unchanged. In both two-active scripts, only the opening docstring differs from the source version. Earlier proof notes quoting archive hashes refer to the originals; use the hashes above for these files.
