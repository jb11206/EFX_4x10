# Worksheet 95 exact necessary physical-source screen

Read `../../FINITE-SOURCE-SCREEN.md` for the mathematical source licence
and exact theorem. This package excludes 4,060 of 4,563 necessary signed
support orbits and retains 503. It does not prove price feasibility of
any survivor or close the whole worksheet. The actual original no-K4
theorem is verified in `../../SCOPE-AUDIT-CONTINUATION.md`; cap ten is
not used. The already checked whole width-(2,2,4) exit is used.

For the initial screen, run these three standard-library programs here:

```sh
python3 -I -S -B structure_scan.py
python3 -I -S -B source_check.py structure_records.json
python3 -I -S -B independent_audit.py
```

The final command independently constructs the same 4,563 signed support
records and compares both oriented physical source lists for every
record. It must print joint necessary residuals 503 and source-count
digest
`0e59b50b008dc44e6857e5f5e45ffd039f179cca21a7f3393a17038b8e02f071`.

The generated full source ledger is about 28.8 MB and is reproducible
from these scripts. It is not duplicated as a raw file.
`generated-sha256.json` records the generated exact JSON hashes.
The exact catalogue and 503-record residual are supplied in compact
JSON, compressed with gzip and encoded as base64. To read them without
executing any proof search:

```sh
python3 -I -S -B - <<'PY'
from pathlib import Path
import base64, gzip, json
for name in ('structure_records.json', 'source_check_survivors.json'):
    raw = gzip.decompress(base64.b64decode(Path(name + '.gz.b64').read_bytes()))
    data = json.loads(raw)
    print(name, len(data))
    Path('saved-' + name).write_text(json.dumps(data, indent=2) + '\n')
PY
```

Each residual source slot is `[S,T,V]`: padded deficient room,
actual continuing inactive tripod, and the actual other active receipt.
The two lists in a record are separately appointed source possibilities,
not a joint physical allocation. The physical spare inside `S` remains
to be supplied by the actual source. The original source itself has
width `(2,3,3)` when the slot sizes are `(3,3,3)`, and width `(3,2,3)`
when they are `(4,3,2)`.

`summary.json` reports counts, provenance, the source-count digest and
the subsequently proved 230-record cofunded refinement. The baseline
503-record result does not depend on that additional hand theorem.
For the comparison with the compressed record, use the [complete sequence](../../EDITION.md).

## Audited cofunded refinement

`../../WIDTH-323-CONTINUATION.md` now proves the whole cofunded source
exit. To apply only that additional theorem to the saved 503 records:

```sh
python3 -I -S -B cofunded_filter.py
```

It compares separate physical-set and integer-mask filters on every
source slot and saves the exact 230-record necessary residual as raw
compact JSON and as `after-cofunded-survivors.json.gz.b64`. The summary
records its digest. The personal cap ten is a conclusion about
these surviving records, not an input to either baseline enumeration
or this filter.

The subsequent 141-record tier described in the [diagnostic note](../../REFINED-SOURCE-FRONTIER.md) is not used to prove the result.
The 230-record residual is the input to the [final screen](../final-source-screen/README.md).
