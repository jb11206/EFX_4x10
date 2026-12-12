# Scoped exact-five replays without the padded funding premise

These archives use unchanged actual prices. Their encoded proof does not assume that the expanded deficient room pays its original marker. Read each archive’s `SOURCE-MAP.md` for the precise physical support and remaining hypotheses. From a fresh extraction verify `SHA256SUMS` and run `python3 -I -B check.py`. The numbers below are fresh local replay counts (charts, literal words, exact integer comparisons, positive-hint RUP steps).

| Physical scope | Source | Fresh replay | SHA-256 |
|---|---|---|---|
| Three specified sole-end, bridge-cold interior books | [Archive](../../SELECTED-SOURCE-MAP.md#source-127) | 258 / 357 / 9,941 / 13,798 | `af12ce7e8bf1b222a820eb92a74d4eef328c9be1a546d3c170b7721b208e3bd2` |
| Five specified sole-end, distinct-single-leaf interior books | [Archive](../../SELECTED-SOURCE-MAP.md#source-126) | 200 / 499 / 10,035 / 13,741 | `709f7a7842ec70c1cd260208c713c8a1ce59a52f4f1c079bc8cd8c0c8c2e60d5` |
| Triangle plus two-edge tail, sole triangle payer and sole terminal payer | [Archive](../../SELECTED-SOURCE-MAP.md#source-132) | 48 / 0 / 121 / 316 | `c442bab75b1f79ed512c0c91534007c43ad58643b2e76821a60d0796c9fc6c4e` |
| Attached four-spoke star with one true star payer; shared end | [Archive](../../SELECTED-SOURCE-MAP.md#source-124) | 18 / 65 / 1,082 / 1,689 | `d0bec3ac388971b49443bbecc5fc15ca8e966be27e30c179807c081eb9fecbeb` |
| Attached shared end and sole true interior actor, remaining external-bridge books | [Archive](../../SELECTED-SOURCE-MAP.md#source-125) | 332 / 709 / 15,899 / 21,457 | `5b6556fce390a4ffd0790d178cf4fb1ab2fb81e64b440d130457be3e0469b5bc` |
| Detached three-/two-spoke stars; true sole small-star payer, three big-star actors, shared big-star key | [Archive](../../SELECTED-SOURCE-MAP.md#source-128) | 695 / 16 / 2,262 / 4,874 | `c51ce348defd7dd6933bda8180ccb3d73e98705bc211b38711294c3211feb2d9` |

The 18- and 332-chart tapes together cover all 18 one-actual-interior/shared-end books. The 695-chart tape uses actual maximal-source cuts and excludes only its stated 16-book scope. Neither argument assumes a strict payment by the expanded old room.

These are scoped exact replays, not Lean proofs. Neither the full five-pair tier nor the full no-three-cover result follows. See the [open source audit](../../SOURCE-PREMISE-AUDIT.md).

### Complete detached triangle plus two-spoke star

[Whole same-price case archive](../../SELECTED-SOURCE-MAP.md#source-130), SHA-256 `3380da5ce653d422b35ff26607e3de08e2b5b07ef1acf913b6e0e28b701a9862`. All 45 real support books are accounted for: 8 sole-triangle and 15 two-plus-two are by hand; 22 sole-star use 33 exact rosters. Independent local fresh replay: 136 words, 2,392 integer cancellations, 4,034 RUP. From the extracted root read `COVERAGE.md`, verify `SHA256SUMS`, and run `./replay.sh`. This joins one entire physical five-pair graph, not the whole tier.

### Complete detached Paw plus paid pair

[Whole same-price case archive](../../SELECTED-SOURCE-MAP.md#source-129), SHA-256 `bf1683ef5b51dae20a5d1379d7e99565db3e9641db71d67ae9b6c9ce8c93908c`. The actual paid graph is four Paw keys plus a disjoint pair, distinct from the exact-four Paw. Four genuine shared-pair support books are hand-only; six sole-pair support books are covered by 262 actual canonical layouts. Independent local fresh replay: 1,214 owner/source words, 10,485 integer checks, 15,009 RUP. From the extracted root read `COVERAGE.md`, verify `SHA256SUMS`, and run `./replay.sh`. No inference of a universal bound or global cover.

### Attached triangle and two-edge tail, shared terminal with multiple triangle actors

[Actual same-price shared-terminal residual](../../SELECTED-SOURCE-MAP.md#source-131), SHA-256 `1d7783fd7a38d9ae322b1df0a5bb0bf071a33806f4060f86d2562f749818f693`. The genuine physical graph is `ab, ac, bc, ad, de`. For this residual the terminal `de` is genuinely shared and there are multiple actual triangle actors. Fresh independent local replay confirms its 334 signed exact layouts, 217 owner/source words, 4,457 integer cancellations and 7,165 RUP. Run `./replay.sh` after a fresh extraction and checking the manifest. The program also independently checks geometry counts of the separate unique-terminal layouts, but does not check their price exclusions. The sole-triangle hand cases and general unique terminal are distinct.
