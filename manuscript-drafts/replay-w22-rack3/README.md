# Worksheet 22: one width-three chart

Of the 34 width-three slots in Worksheet 22, exactly one reaches Rack 3. The labelled rooms, in the order **W, D, K, B**, are **ac, buv, dkl, h**, with **z free**. The proof tests nine additional complete owner maps together with the original funding, stock, improvement and literal-deletion conditions. It verifies 426 exact integer contradictions and 559 positive-hint RUP additions, ending in the empty clause. The nine maps are alternatives in the argument, not nine EFX solutions.

### The source of the chart

Use the five bit positions ab, ac, ad, bc and bd. Under the simultaneous interchange of the physical labels c and d, the retained book (11,21) becomes (21,11) and its rooms ad, buv, ckl, h become ac, buv, dkl, h. The row roles and the spare do not move. The fresh domain calculation gives 13 matched W22 books, 122 width-four slots and 34 width-three slots. Nineteen width-three slots close by eligible swaps. The other 15 reach racks 1 through 7 with respective multiplicities **3, 4, 1, 1, 2, 2, 2**.

The numerical conclusion is conditional on this source at the designated marker. The [attainment argument](mathematics/attainment.md) uses the W3 three-plus-one mixed alternative to obtain a one-free maximiser for W. Keeping W’s physical room fixed, choose a maximiser of the sum of the other continuing receipts. The [chart hypotheses](mathematics/chart-hypotheses.md) explain the resulting physical comparisons. The W2 four-funded exit and the outer limiting argument for weak original prices remain separate. Zero-valued physical goods are not removed.

**Scope.** The original numerical checker takes the single rack number 3; it has no low/high flag. This is not a separate verification of a 53-clause presentation, of the price proofs for the other six racks, or of any width-four price proof. It does not by itself close Worksheet 22.

### Check offline

Use a trusted copy of this directory and an unoptimised Python 3.11 or newer. The verifier needs only the standard library. From this directory:

    python3 -IBS review.py inspect
    python3 -IBS review.py replay

The first command checks the exact source and result files; it does not repeat the proof. The second runs the Rack 3 price check, the physical geometry, the slot assignment and the retained-source reconstruction. It accepts only if all four exit successfully on the supplied inputs, each complete output matches, and the W22 projection agrees. No saved calculation can be passed as input. A successful replay prints the verified result to standard output and writes no files.

[Sources and dependencies](SOURCES.json) lists the input files for each computation. The [result](RESULT.json) records the chart, counts and four output fingerprints. Its fingerprints identify content, not a person, computer or run.
