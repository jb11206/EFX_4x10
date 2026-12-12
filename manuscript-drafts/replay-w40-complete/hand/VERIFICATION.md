# Worksheet 40: evidence for the ten graph cases

This records the evidence for [PROOF.md](PROOF.md), whose scope is exactly six
funded ordinary physical pairs, at least three actual active rows, triangle-free
and nonstar, at the stated genuine source. The proof is a written structural
and source reduction to ten complete graph exclusions. The certificate replays
below verify the arithmetic and finite source coverage of those exclusions;
they do not replace their written source hypotheses or hand joins.

## 1. Files in the reading edition

Run the [local reader](../README.md) from the directory containing `replay.py`. It reconstructs ten archives. The table gives the names and SHA-256 values of those files, not the separate transport parts.

| Graph | Restored archive | SHA-256 |
|---|---|---|
| G05 | `exact-six-G05-complete.tgz` | `ba510594ee17c6361c2a2b0abc84c61566300ec97fac8d2d02ef3059500f128a` |
| G17 | `exact-six-G17-complete.tgz` | `037c1464803bb9d7cc3ab0fc76ed1f76300cea47c75af135ab0f3598e014c014` |
| G20 | `exact-six-G20-complete.tgz` | `f684df225d5861e66d7f42129efcba9975de61c95279c74a57b5f0d098e3732f` |
| G37 | `exact-six-G37-complete.tgz` | `b464dd54fa0ccad04d866af250968536ff9715d9cf3d111e4ce2fc9a688df17f` |
| G38 | `exact-six-G38-complete.tgz` | `3535504c10e11ce884426b1c2584d4920deb1cdd8641faf1791835e4a7d8beba` |
| G39 | `exact-six-G39-complete.tgz` | `036f100930e0e1c86908bfed7ed806241c7b08d5782e973d2ccd8ac806df4ad5` |
| G40 | `G40-math-only.tgz` | `c93a10821acd662153b38226808fd14a9b917217c50147a864d2075cac923159` |
| G50 | `exact-six-G50-complete.tgz` | `4bfc25c846f6d8ce91b80bf35d2582909b08d2936c9c6e4ea22c6b0d6627e38e` |
| G53 | `exact-six-G53-complete.tgz` | `8a2a056072b1d409ca3912aceedfd326d4fc751e1e3bb5567ab44c7eac5375f9` |
| G56 | `exact-six-G56-complete.tgz` | `95e80be01db9fc30436b5574c3e8d2c0217441b8bcf57ac8bf789d13042c4d7b` |

Nine digests match the original records of 5 December 2026. For G40 the historical archive `exact-six-G40-whole-graph-join.tgz` had SHA-256 `09952b99f19afdee9605b85999b710881f6ba94e9823c1d07c813dcfe17a1c04`. Use **`G40-math-only.tgz`** above. The [difference record](../G40-archival-difference.json) identifies the omitted optional attachment. The [comparison](../G40-transport-comparison.json) records 914 unchanged regular files and 12 unchanged directories across the two affected archive levels. It distinguishes the two changed manifests. The historical attachment is not needed for the mathematical replay.

## 2. Local replay

Use Python 3.12 or later with assertions enabled, Bash, GNU gzip, tar and coreutils. From the Worksheet 40 directory run:

```sh
python3 -ISB replay.py
```

This regenerates the graph census, restores the ten archives from [the local part list](../data/manifest.json) and checks their digests. It runs the original graph checks and two G50 negative controls. To inspect the archives instead, the following command performs the census and restoration but does not run the graph checks. Choose a new output directory.

```sh
python3 -ISB replay.py --extract restored-w40
```

The table describes the internal graph checks. They are not extra commands needed after the full replay.

| Graph | Original entry and included domains |
|---|---|
| G05 | Root `bash replay.sh`: `G05-anchor3/replay-all.py 29`, the nine `G05-anchor3-cross0` through `cross8` `replay_chart.py 27` calls, `G05-anchor2/replay-all.py 101`, and `G05-leaf2/replay-all.py 47`. The first domain has 28 exact base tapes; its last frame is handled by the nine cross leaves. |
| G17 | Root `bash replay.sh`: private/shared component (365), leaf/two-shared component (197 and 236), and full-anchor component (158 base exact tapes, two hand frames, 54 reciprocal leaves covering the other four frames). |
| G20 | Root `bash replay.sh`: all real maximum-two components, maximum-three reciprocal and two three-book types, corrected full-anchor and its independently proved opposite-exclusive reciprocal. |
| G37 | Root `bash replay.sh`: all maximum-two, maximum-three and maximum-four packages, including 32 simultaneous actual-source terminals. |
| G38 | Root `bash replay.sh`: private pair (208), mixed pair (395), shared leaf (136), and full anchor (198 exact tapes plus its hand exceptional frame). |
| G39 | Root `bash replay.sh`: complete maximum-two and maximum-four packages, then the pure-private, full-smaller-anchor and mixed maximum-three limbs. Both special moved-marker terminal modes are included. |
| G40 | Root `bash replay.sh`: max-five, max-two, pure-four, pure-three, mixed-four and mixed-three, in `order.txt`; then `python3 -B verify-successor-map.py <stage-directory>` on the common extracted-stage directory. |
| G50 | Root `bash replay.sh`: `G50-solepair/replay-all.py 16`, `G50-share4/replay-all.py 42`, and `G50-share3/replay-all.py 106`. |
| G53 | Root `bash replay.sh`: `G53-sole2s0/replay-all.py 32`, `G53-sole4s0/replay-all.py 10`, `G53-split2s1/replay-all.py 258`, `G53-split4s3/replay-all.py 210`, and `G53-split4s2/replay-all.py 373`. |
| G56 | Root `bash replay.sh`: `G56-sole3s0/replay-all.py 27` and `G56-split3s2/replay-all.py 283`. |

Each listed Python command is run inside its own named component directory
with `python3 -B`; the original shell entries compare its output with that
component's sealed `replay.audit`. For G50/G53/G56 the original review ran
these ten lane commands directly and recorded exit status and exact transcript
equality individually.

## 3. Recorded results

These are the results reported for the original proofs. The [distribution record](../NATIVE-EVIDENCE.json) describes the separate segmented check: it identifies the original replay inputs for nine graphs (11,305 regular-file entries), records six matching output transcripts for the distributed files, and lists the six G40 stages and the final successor check. It does not claim that a single fresh run of this edition produced the historical transcripts.

| Graph | Recorded result |
|---|---|
| G05 | All 185 exact terminal tapes passed: 28 base full-anchor, 9 cross leaves, 101 two-spoke anchor, 47 leaf-centred. |
| G17 | All 1,010 exact terminals passed; the two additional private reciprocal hand frames were checked in the source review. |
| G20 | All 1,546 exact terminals passed, including 128 actual reciprocal charts and 123 corrected primary terminals plus seven proved reciprocal routes. |
| G37 | All 1,938 exact terminals passed, including the 32 simultaneous physical-source charts. |
| G38 | All 937 exact terminals passed; the exceptional full-anchor frame 31 was checked by the noncircular reciprocal native argument. |
| G39 | All 1,439 exact terminals passed: 460 at maximum two, 498 at maximum four, and 115/106/260 in the three ordered maximum-three limbs. Both `n18_relowered_cross_spoke` and `n18_six_actual_subset_gap` were replayed. |
| G40 | All six complete stages passed. Mixed four reports 179 exact terminals and two hand frames; mixed three covers all 262 sources. The independent map check reports 524 physical one-coordinate candidate successors in each of three D04 tables. |
| G50 | All 164 exact terminals passed across 16/42/106-chart lanes; every lane exited zero and matched its sealed audit. |
| G53 | All 883 exact terminals passed across 32/10/258/210/373-chart lanes; every lane exited zero and matched its sealed audit. |
| G56 | All 310 exact terminals passed across 27/283-chart lanes; every lane exited zero and matched its sealed audit. |

The catalogue review records the recursive archive/manifest receipt for
G20/G37/G39: those three families have 20,538 checked manifest entries.

## 4. Written arguments

Read [the structural proof](PROOF.md), [the source lemmas](SOURCE-LEMMAS.md) and [the three detached cases](DIRECT-SOURCE-READBACK.md). The finite checks do not establish their hypotheses.

The following internal archive documents are material parts of the exact
citations. Their bytes are covered by the archive hashes and manifests above.

| Graph family | Principal written source/join documents |
|---|---|
| G05 | `INDEX.md`, `G05-LAST-ANCHOR3-CROSS-SOURCE.md`, `TRIANGLE-FREE-WIDEST-STAR.md`, `QUIET-4-3-PAIR-SCALAR.md`, `QUIET-5-2-2-PAIR-SCALAR.md`. |
| G17 | Complete `README.md`; full-anchor `README.md`, `G17-FULL-LAST6-HAND.md`, `G17-FULL-CROSS-MODES.md`; the included genuine shared-pair and quiet-source notes. |
| G20 | Complete and component `README.md` files; corrected full-anchor `JOIN.md`; reciprocal `INLET.md`; D05/D06 and maximum-three reciprocal source notes. |
| G37 | Complete and height-specific `README.md` files; `ACTUAL-TWO-BOOK-SOURCE.md`; the maximum-four reciprocal, fixed-packet priorities and simultaneous-source join. |
| G38 | Complete and full-anchor `README.md`; `OLD-EXACT-SHARED-SOURCE.md`, `SHARED-PAIR-SOURCE-NATIVE.md`, `CONNECTED-WIDEST-PROJECTION.md`, and the quiet-source notes. |
| G39 | Complete and height-specific `README.md`; pure-b `CROSS-HEIGHT.md` and `FINAL-SOURCE.md`, interpreted with the complete README's finished terminal status and the two replayed moved-marker modes. |
| G40 | Root `JOIN.md` and six stage READMEs/source notes; `MAXIMAL-G40-ACTUAL-FUNDING-INLET.md`, the pure-three cross-height successor, actual fixed-packet priorities, and the mixed-three/mixed-four successor map. |
| G50 | `G50-INLET.md`, `G50-SOLEPAIR-REPAIR.md`, the shared-opposite and sole-star hand arguments with their cited original-price dependencies. |
| G53 and G56 | `DETACHED-STARS-INLET.md`, `SOLE-LARGE-STAR-SHARING-HAND.md`, `SHARED-OPPOSITE-EXITS.md`, and the actual author/source splits. |

The source audit checked that every real source maps to a permitted canonical
chart, every actual payer role is in the role partition, and every conditional
quiet/native restriction has its actual pair, co-sponsors, observer and room
width. A canonical chart need not have a realizable price witness; the source
implication runs from actual sources into the checked chart family. Independently selected sources keep all possible physical embeddings;
no common continuing owner is inferred. The two marker-moving families use the
safe-lowering and fixed-designated-family lemmas in
[SOURCE-LEMMAS.md](SOURCE-LEMMAS.md), together with their explicit successor
branches. No general padded-room funding premise is used.

The G05/G17/G38 reciprocal hand exits are logically later than their
independent base tapes. The G37 simultaneous source charts retain both real
sources. The G39 inherited seven-key panel is its specific proved source, not
an invocation of an unrestricted seven-key theorem. The G40 stage order is
acyclic and explicitly handles the new real sponsors after a permitted marker
change. These facts are written proof obligations; the integer checker alone
cannot establish them.

## 5. Structural check

The hand proof in PROOF sections 1–4 establishes the structural theorem. The
small census script independently checks its graph labels, eleven cover
descriptions, ten distinct isomorphism types, matching numbers, covers and
agreement with the exact 63-row census. It neither searches prices nor assumes
that a support book has a price witness.

The full replay invokes the structural check. To inspect just this comparison, run the following in the same Worksheet 40 directory:

```sh
python3 -ISB check-structure.py six-census.audit
```

Use the supplied [six-census.audit](../six-census.audit), SHA-256 `24c254b0cba03419e63466d17fa4aed864387ce03ad05e3aae37dccdde9d342d`. The older record quoted `df7ffa5718348ed4865b9c4ed7fc9dd13c7f30145de14da8b1471b1057a74eaf` for a different file. This edition uses the supplied 63-row census. The ten physical keys in the proof match both the supplied census and [the structural checker](../check-structure.py). The expected last line is:

```text
PASS: 11 cover descriptions give exactly 10 graph types; exact keys agree with the 63-row census.
```

## 6. What the checks establish

The certificate checker reconstructs integer comparison forms on the forty
real singleton prices. Positive literals are weak comparisons and their
negations are strict complementary comparisons. Positive integer combinations
with zero coefficient vector and at least one strict term certify impossible
conjunctions. The Boolean replay checks the resulting reverse-unit-propagation
steps to a final empty clause. Physical allocation words use disjoint actual
sets and enumerate all literal deletions.

The mathematical licence for the initial clauses is supplied by the genuine
source, the written conditional source lemmas, actual designated maximality,
and the no-stock/eta-stock arguments in SOURCE-LEMMAS. The hand role dispatches
and source joins ensure that every real bad input reaches a checked branch.
The resulting claim is a checked written proof of **Worksheet 40 only**, by
exact citation and exhaustive source dispatch. It is not an end-to-end Lean
formalisation and does not close the remaining six-pair leaves or the general
four-agent, ten-good problem.
