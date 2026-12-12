# Common two-active, triangle-free worksheet lemma

The local hand proof in PROOF.md discharges six assigned physical bad-profile cases: 68, 76, 84, 92, 100 and 108 (nine through fourteen paid pairs). The proof only needs the genuine source for a larger-degree active agent; its argument does not require the source's optimality. The four higher-count cases also have a shorter independent ten-edge bound. Do not add these overlapping results. No claim here concerns the rest of the worksheets.

Run `python3 -I check.py` (Python 3.10+, standard library). The checker is supplementary: the genuine-source theorem and the economic/deletion arguments are hand mathematics, not conclusions of a finite census. Only the two centres are renamed; the other seven ordinary goods are separately labelled. Name the row with a weakly larger degree first, including equal degrees. No assumption about actual realisability of each counted pair of star books is required.

| Edge count | Ordered books | Marked retained arrangements | Form I marked recuts | Form II marked recuts |
|---:|---:|---:|---:|---:|
|9|1,001|2,100|75,600|73,920|
|10|721|1,575|56,700|60,480|
|11|182|0|0|0|
|12|70|0|0|0|
|13|7|0|0|0|
|14|1|0|0|0|

A marked retained arrangement specifies A's leaf set P, B's leaf set Q, the inactive triple Z, and a physical B-mate y outside Z from the old pair or the append veto. The proof implies every such surviving triple is Z={p}∪(F∖P) and |P|=5. For Form I the checker enumerates all placements of the third good of the vetoed append, of the free good inside it, and of the transferred good in the old B-room. Different choices of the marked veto witness can describe the same source. In Form II it checks all free goods and all eligible pair splits, not just those a particular valuation minimises. These are labelled structural tests, not counts of different EFX allocations or genuinely realisable markets.

A second calculation checks all four columns. The number of book pairs at degrees a≥b with a+b=n is binom(7,a)binom(7,b). For |P|=5,b=n−5, exactly binom(7,5)binom(5,k)binom(2,b−k) books have k common mates. Each has k choices for the marked y. For each such choice there are 4×3×3 Form I recuts, or 4×[10−binom(5−k,2)] Form II recuts. The latter number tests every eligible pair. When k=1 two disjoint eligible pairs need not exist; the included eight-edge example verifies this finite boundary without claiming an EFX counterexample. The script checks nonnegative physical union/disjointness; budget comparisons are proved in the text.
