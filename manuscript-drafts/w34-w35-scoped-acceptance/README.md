# Two diamond residuals: checked results for W34 and W35

At the stated original prices, every assigned three-active W34 book and every assigned four-active W35 book was checked. Their two sets of 34 physical payer books are disjoint and their union is exactly the frozen 68-book assignment. The W34 domain was rebuilt from its physical conditions; all 702 W34 and 152 W35 issuer/order incidences were tested. Across both assignments the price checks verified 302 complete words, 26 four-funded partial words, 1,966 integer cancellations, 2,813 Boolean propagation steps and 9,762 literal-deletion heads.

## What was run

All six original programs ran against the same new source edition, in separate isolated executions. The original terminal predicate then read the actual outputs and the physical baseline. The six [program and output identities](measured-results.json) and their verbatim standard outputs are supplied. The [canonical summary](summary.json) differs from the preceding edition only in the digest of the shared input archive. These were segmented checks, not one uninterrupted run of the original wrapper. Neither W36 nor an unrestricted theorem was checked by this experiment.

To check this supplement’s stored output bytes, run `python3 -IBS compare-results.py`. To compare with the output directory you obtained by independently running the W34/W35 source reader, run `python3 -IBS compare-results.py YOUR_OUTPUT_DIRECTORY`. This comparison does not execute a proof or establish how any comparison directory was produced. The source archive and the large rebuilt W34 JSON are identified by their digests, not republished here.

## What is assumed

There are four labelled agents, ten physical goods, a fixed positive subset-generic profile with strict common favourite h, and exactly the five paid ordinary edges of a diamond. There is a genuine disjoint matching with distinct sponsors, no row paying all five edges, and a unique indispensable row F. W3 supplies a literal EFX source at **these same prices**: F holds an ordinary deficient bundle worth strictly more to F than any one of its ordinary goods, two other rows are genuinely funded, h is bare at the fourth row, and exactly one ordinary good is unassigned. The local conclusion is a complete literal EFX allocation **or** a genuine four-funded partial. W2 is needed to infer a possibly different complete allocation from the partial. The finite computations do not establish either imported theorem, the weak-profile reduction, or the written stock and exchange lemmas by themselves.

## Why the seven earlier keys are separate

The three-active split is 85 = 51 stock exits + 34 assigned W34 residuals. The four-active split is 320 = 7 previously excluded + 279 stock exits + 34 assigned W35 residuals. The seven excluded keys, in physical pair bit order ab, ac, ad, bc, bd, are:

| | | |
|---|---|---|
| (2,2,9,20) | (2,3,9,20) | (2,9,10,20) |
| (2,9,11,20) | (3,9,10,20) | (3,9,11,20) |
| (3,10,11,20) | | |

No historical price certificate for those seven is counted among the newly checked 34 W35 keys. The separate [seven-key source map](prior-seven-sources.json) identifies both the historical archive for each book and a smaller independent route already present in W36. In that route, the written two-pure-fours stock argument uses readiness of the three rows other than the actual indispensable row; it does not assume readiness at F. The `pure7` check verifies both physical stock predicates at each actual obligation, enumerates disjoint paid reserves and the real missing holder, and checks the physical deletion heads of the four-isolate room. This is a separate calculation from the 330 other stock keys.

The seven outputs were independently recorded in an earlier authenticated W36 run. Its executable and the new edition have the **same** seven-key function; only the custody pin for the shared input TGZ changed. The current W36 exchange driver also requires its genuine 562-key joined predecessor. The earlier output is not a fresh W36 result, and this supplement does not claim that the old historical seven archives were downloaded or replayed.
