# Worksheet 95: reading and verification

The [proof](PROOF.md) goes from the 4,563 necessary signed support orbits to 503, then 230, then none. The later 141-record diagnostic is not used. The [initial screen](workings/finite-source-screen/README.md) and [independent comparison](workings/final-source-screen/README.md) describe the two stages of the [six-command replay](replay.sh). The [final audit](FINAL-AUDIT.md) supersedes intermediate reports of cases still open.

The reading copies give local references to the supplied hand arguments and remove historical working instructions. Neither the numerical inputs nor the six programs and their launcher have changed. Hashes quoted in the older written reviews refer to the reviewed texts, not the typography of this edition. The former execution logs and their packaging manifest are not needed: the programs regenerate the finite lists, and the [structured comparison](workings/final-source-screen/independent-summary.json) records what was checked.

The [no-four-clique case licences](../../frontier-package/original-no-k4/CASE-LICENCES.md) apply to the two-active case. Only the source lemmas in [W80, Sections 2-6](../../01-funded-receipts-extension/pro-prompts/pro-prompt-080/SOURCE-LEMMAS-READING.md) are imported, not its count.

## Check the handoff between the two screens

The third command checks the regenerated ledger. The fourth reads an existing compressed copy of the 503 surviving records, not the newly written JSON. To compare the two before proceeding, use this sequence **instead of** running the launcher on its own. Start from a fresh writable copy of this worksheet directory with Python 3.12. Keep assertions enabled.

```sh
set -eu
(
  cd workings/finite-source-screen
  python3 -ISB structure_scan.py
  python3 -ISB source_check.py structure_records.json
  python3 -ISB independent_audit.py
)
python3 -ISB verify-source-handoff.py
(
  cd workings/finite-source-screen
  python3 -ISB cofunded_filter.py
)
(
  cd workings/final-source-screen
  python3 -ISB source_filter.py
  python3 -ISB independent_check.py
)
```

The [comparison](verify-source-handoff.py) checks the [recorded digest](workings/finite-source-screen/generated-sha256.json) and every field of the [packaged input](workings/finite-source-screen/source_check_survivors.json.gz.b64), including both lists of nominated sources. It adds a data-integrity check to the six original commands, not a seventh mathematical step. A match alone says nothing about the validity of the reductions.
