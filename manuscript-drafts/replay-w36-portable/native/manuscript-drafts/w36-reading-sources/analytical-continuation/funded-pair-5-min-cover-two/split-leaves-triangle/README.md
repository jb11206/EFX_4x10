# Triangle with leaves on two different vertices

**This exact-five graph is excluded** at the unchanged prices in the actual simultaneously normalised 4×10 obstruction. Its paid pairs are `ab, ac, bc, ax, by`. The [theorem and proof](THEOREM.md) give the precise inlet, the eleven support subfamilies and why the arithmetic certifies them. No padded-marker funding assumption is used.

All 1,061 support books are covered: 29 by hand and 1,032 by solver-free exact replay across 15,919 terminal charts, checking 28,015 physical allocation words, 684,982 signed integer steps and 909,319 reverse-unit-propagation steps. This is one physical graph exclusion, not the whole five-pair tier or an end-to-end Lean result.

## Replay

Download the [complete join and hash manifest](../../../SELECTED-SOURCE-MAP.md#source-123), SHA-256 `ac1baf9acb18b3897de657885c48d4c331cf819116d1d6472932399e473547df`. Reconstruct the eleven named inputs below in one directory by concatenating each numbered archive's parts in order; keep the base filenames. Extract the join, then run `sh replay-complete.sh /absolute/path/to/inputs`. The replay checks every full-archive hash before extracting and verifying its certificates.

- 2+2, 61 exact + 29 hand: [archive](../../../SELECTED-SOURCE-MAP.md#source-109)
- 1+3 sole ac, 49: [archive](../../../SELECTED-SOURCE-MAP.md#source-122)
- 1+3 outside ac, 75: [archive](../../../SELECTED-SOURCE-MAP.md#source-121)
- 1+2 sole ac, 103: [part 000](../../../SELECTED-SOURCE-MAP.md#source-118), [part 001](../../../SELECTED-SOURCE-MAP.md#source-119), [part 002](../../../SELECTED-SOURCE-MAP.md#source-120)
- 1+2 ac at a by author, 100: [archive](../../../SELECTED-SOURCE-MAP.md#source-117)
- 1+2 actual spare ac, 266: [part 000](../../../SELECTED-SOURCE-MAP.md#source-104), [part 001](../../../SELECTED-SOURCE-MAP.md#source-105), [part 002](../../../SELECTED-SOURCE-MAP.md#source-106)
- 1+1 b-star, 94: [part 000](../../../SELECTED-SOURCE-MAP.md#source-110), [part 001](../../../SELECTED-SOURCE-MAP.md#source-111), [part 002](../../../SELECTED-SOURCE-MAP.md#source-112)
- 1+1 cross-only, 2: [archive](../../../SELECTED-SOURCE-MAP.md#source-113)
- 1+1 forced reciprocal, 43: [archive](../../../SELECTED-SOURCE-MAP.md#source-114)
- 1+1 actual one-spare, 35: [part 000](../../../SELECTED-SOURCE-MAP.md#source-101), [part 001](../../../SELECTED-SOURCE-MAP.md#source-102), [part 002](../../../SELECTED-SOURCE-MAP.md#source-103)
- 1+1 guarded reciprocal, 204: [part 000](../../../SELECTED-SOURCE-MAP.md#source-115), [part 001](../../../SELECTED-SOURCE-MAP.md#source-116)

The generic [double-shared](../../../SELECTED-SOURCE-MAP.md#source-108) and [b-star](../../../SELECTED-SOURCE-MAP.md#source-107) components are independently checked in Lean; this does not substitute for the finite tapes.
