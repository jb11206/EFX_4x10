# No-three-cover price evidence, fourteen to eighteen paid pairs

The proof has **two separate obligations**. The hand argument and the physical check take the actual labelled sources to the numerical charts. The price verifiers then test those charts. Neither a checksum nor the chart arithmetic alone proves the first implication. In particular, no change of marker is presumed to preserve the cap or the individual-clique exclusion. Use the hypotheses at the actual profile named in each hand chapter.

**Start in this folder.** With Python 3.11 or newer, run the following input-only check. It reads the [source manifest](price-files.json), all ten numerical directories and their construction files, and the seven hand archives. It does not prove an inequality.

```sh
python3 -ISB check-price-files.py
```

[Input-check source](check-price-files.py). The price files are already unpacked. No earlier repository or separately downloaded archive is needed. Original checkers, constructor programs, menus and proof records have not been edited. The records quoted in the worksheet introductions refer to the original runs, not a repeat of the mathematics by this file check. The presentation changes are listed below.

## Physical and hand inputs

Use a new directory for the mathematical chapters. The following seven archives have disjoint file sets and are extracted into that **same** directory. Reuse the directory only for this single extraction. Here and below the commands assume a POSIX shell, tar with xz support, and Python with assertions enabled.

- [original-clique-hand.tar.xz](../replay-original-no-k4-hand/original-clique-hand.tar.xz)
- [upper-no-cover.tar.xz](upper-no-cover.tar.xz)
- [fourteen-no-cover.tar.xz](../replay-w115-complete/fourteen-no-cover.tar.xz)
- [fifteen-no-cover.tar.xz](../replay-w121/fifteen-no-cover.tar.xz)
- [sixteen-no-cover.tar.xz](../replay-w128/sixteen-no-cover.tar.xz)
- [w46-w57-reader.tar.xz](../replay-w46-w57/w46-w57-reader.tar.xz)
- [w67-w75-reader.tar.xz](../replay-w67-w75/w67-w75-reader.tar.xz)

```sh
set -eu
H=$(mktemp -d)
tar -xJf "../replay-original-no-k4-hand/original-clique-hand.tar.xz" -C "$H"
tar -xJf "upper-no-cover.tar.xz" -C "$H"
tar -xJf "../replay-w115-complete/fourteen-no-cover.tar.xz" -C "$H"
tar -xJf "../replay-w121/fifteen-no-cover.tar.xz" -C "$H"
tar -xJf "../replay-w128/sixteen-no-cover.tar.xz" -C "$H"
tar -xJf "../replay-w46-w57/w46-w57-reader.tar.xz" -C "$H"
tar -xJf "../replay-w67-w75/w67-w75-reader.tar.xz" -C "$H"
R="$PWD/prices"
M="$H/mathematics"
python3 -ISB "$M/fourteen-no-cover/verify_physical.py" "$R"
python3 -ISB "$M/fifteen-no-cover/verify_physical.py" "$R/fifteen-mixed-near-triangle-opposite-exact"
python3 -ISB "$M/sixteen-no-cover/verify_physical.py" "$R/sixteen-mixed-near-triangle-opposite-exact"
python3 -ISB "$M/upper-no-cover/verify_physical.py" "$R/seventeen-mixed-near-triangle-exact/check.py" "$R/eighteen-triangle-exact/check.py"
```

Read `mathematics/fourteen-no-cover/theorem.md`, `mathematics/fifteen-no-cover/theorem.md`, `mathematics/sixteen-no-cover/README.md` and `mathematics/upper-no-cover/README.md`. The fifteen-pair physical verifier imports the sixteen-pair source by identity. The original-clique proof uses `mathematics/W046.md` §2.4. For the common marker use the [attained-source theorem](../replay-w3-complete/README.md) and the [ordinary stock guard](../replay-w40-complete/hand/ORIGINAL-STOCK-GUARD.md). The original clique premise is the [full original-profile licence](../replay-original-no-k4-hand/README.md), not just a link to its hand chapter.

## Numerical inputs

| Pairs | Chart inputs | Numerical directory | Licence |
|---:|---:|---|---|
| 14 | 284 | [k5-four-leaves-strong-g-exact](prices/k5-four-leaves-strong-g-exact/README.md) | [Source map](prices/k5-four-leaves-strong-g-exact/SOURCE-MAP.md) |
| 14 | 16 | [one-external-four-hole-rival-exact](prices/one-external-four-hole-rival-exact/README.md) | [Source map](prices/one-external-four-hole-rival-exact/SOURCE-MAP.md) |
| 14 | 929 | [fourteen-nonk5-mixed-opposite-exact](prices/fourteen-nonk5-mixed-opposite-exact/README.md) | [Source map](prices/fourteen-nonk5-mixed-opposite-exact/SOURCE-MAP.md) |
| 14 | 135 | [k5-one-external-two-native-rows-veto-exact](prices/k5-one-external-two-native-rows-veto-exact/README.md) | [Source map](prices/k5-one-external-two-native-rows-veto-exact/SOURCE-MAP.md) |
| 14 | 1,774 | [k5-one-external-single-z-cold-exact](prices/k5-one-external-single-z-cold-exact/README.md) | [Source map](prices/k5-one-external-single-z-cold-exact/SOURCE-MAP.md) |
| 14 | 2,060 | [k5-one-external-single-x-hot-exact](prices/k5-one-external-single-x-hot-exact/README.md) | [Source map](prices/k5-one-external-single-x-hot-exact/SOURCE-MAP.md) |
| 15 | 415 | [fifteen-mixed-near-triangle-opposite-exact](prices/fifteen-mixed-near-triangle-opposite-exact/README.md) | [Source map](prices/fifteen-mixed-near-triangle-opposite-exact/SOURCE-MAP.md) |
| 16 | 105 | [sixteen-mixed-near-triangle-opposite-exact](prices/sixteen-mixed-near-triangle-opposite-exact/README.md) | [Source map](prices/sixteen-mixed-near-triangle-opposite-exact/SOURCE-MAP.md) |
| 17 | 19 | [seventeen-mixed-near-triangle-exact](prices/seventeen-mixed-near-triangle-exact/README.md) | [Source map](prices/seventeen-mixed-near-triangle-exact/SOURCE-MAP.md) |
| 18 | 3 | [eighteen-triangle-exact](prices/eighteen-triangle-exact/README.md) | [Source map](prices/eighteen-triangle-exact/SOURCE-MAP.md) |

From this same folder, check the inputs as above, then run each numerical verifier. A reader checking selected counts can run the corresponding lines alone. Each process must exit successfully. The total is 5,740 chart inputs, not a count of physical placements or independent theorems.

```sh
set -eu
(cd "prices/k5-four-leaves-strong-g-exact" && python3 -ISB check.py)
(cd "prices/one-external-four-hole-rival-exact" && python3 -ISB check.py)
(cd "prices/fourteen-nonk5-mixed-opposite-exact" && python3 -ISB check.py)
(cd "prices/k5-one-external-two-native-rows-veto-exact" && python3 -ISB check.py)
(cd "prices/k5-one-external-single-z-cold-exact" && python3 -ISB check.py)
(cd "prices/k5-one-external-single-x-hot-exact" && python3 -ISB check.py)
(cd "prices/fifteen-mixed-near-triangle-opposite-exact" && python3 -ISB check.py)
(cd "prices/sixteen-mixed-near-triangle-opposite-exact" && python3 -ISB check.py)
(cd "prices/seventeen-mixed-near-triangle-exact" && python3 -ISB check.py)
(cd "prices/eighteen-triangle-exact" && python3 -ISB check.py)
```

The six fourteen-pair verifiers are exactly those of the original loop, now invoked directly on their already unpacked inputs. At fifteen and sixteen only the mixed-opponent charts are used by these arguments. The other numerical branches of the historical carriers are not premises. For seventeen and eighteen, the constructor is in the numerical `check.py` itself. The 19 and 3 chart lists are covered by 252 and 28 labelled continuations respectively, as explained by the upper hand chapter.

## Source-map references

Each “source map” link in the table opens a licence for that numerical programme. Its references back to the mathematics are to the files below, relative to the common extraction directory. The old citation names are shown for identification; they are not additional required files. For eighteen, read the two-apex argument together with `mathematics/upper-no-cover/mixed-structure.md`, `18-opponents.md`, `18-old-source.md` and `18-signs.md` from that chapter.

- `eighteen-no-three-core-structure.md`: `mathematics/apex/two-apex.md`.
- `eighteen-triangle-last-book-reduction.md`: `mathematics/upper-no-cover/18-old-source.md`.
- `eighteen-triangle-one-sparse-side.md`: `mathematics/upper-no-cover/18-opponents.md`.
- `fifteen-mixed-near-triangle-opposite-reduction.md`: `mathematics/fifteen-no-cover/old-sources.md`.
- `fourteen-nonk5-mixed-opposite-reduction.md`: `mathematics/fourteen-no-cover/fourteen-nonk5-mixed-opposite-reduction.md`.
- `k5-four-leaves-nonmixed-two-types.md`: `mathematics/fourteen-no-cover/k5-four-leaves-nonmixed-two-types.md`.
- `k5-one-external-isolated-triangle-bridge.md`: `mathematics/fourteen-no-cover/k5-one-external-isolated-triangle-bridge.md`.
- `k5-one-external-two-native-rows-reduction.md`: `mathematics/fourteen-no-cover/k5-one-external-two-native-rows-reduction.md`.
- `one-external-four-hole-rival-reduction.md`: `mathematics/fourteen-no-cover/one-external-four-hole-rival-reduction.md`.
- `one-external-k5-hot-x-reduction.md`: `mathematics/fourteen-no-cover/one-external-k5-hot-x-reduction.md`.
- `one-external-k5-single-row-cold-tail-inlet.md`: `mathematics/fourteen-no-cover/one-external-k5-single-row-cold-tail-inlet.md`.
- `sixteen-mixed-near-triangle-opposite-reduction.md`: `mathematics/sixteen-no-cover/old-sources.md`.

## Edition note

The original outer transports are replaced here by the exact required subdirectories. Only links in ten accompanying Markdown documents and the affected checksum lists have changed inside those directories. The eighteen-pair source map was not in that folder's historical six-entry checklist; it is included in this edition's seven-entry checklist. The source manifest records historical transport identities for comparison only. No archived shell launcher, unrelated price family or external prose is required for the stated commands.
