# From the 128 hypotheses to their proofs

Start with the [case register](../reader-case-register/CASE-REGISTER.md) for the hypotheses or the [table of local proofs](../reader-case-register/READER-ENTRANCES.md) for the evidence. Worksheets 1–4 establish the common reductions. Worksheets 5–128 exclude the resulting cases at their stated inputs. The final assembly, numbered 129, is not another case. These documents play different roles: the index below can detect a changed hypothesis or the wrong document, but it cannot establish a price inequality or a hand argument.

## Check the local index

From the top of the reader tree run:

```sh
python3 -ISB manuscript-drafts/replay-w129-scope-register/check-reader.py
```

A successful check ends with **128/128 entries, 87 distinct first documents**. Shared arguments account for the smaller number of documents; Worksheet 38 needs two. Check that the last line appears and the command exits successfully. A successful inverse check by itself is not a successful local check.

The [current map](scope-map-reader.json) uses the same hypotheses as the [original map](scope-map-128.json). The [change register](reader-changes.json) gives the old and new Git blob identifiers and the edits to the table. The checker restores the original table in memory, checks its SHA-256 digest, reverses the map changes, compares every original predicate and checks the physical documents at the current paths. The original table is not a second set of live links. The [unchanged checker](check-original-joins.py) and its [fixed predicates](fixed-original-scopes.json) are included. Do not use the historical map with the current document paths.

## What to read with the calculations

- [W2](../replay-w2-neutral-reading/README.md) gives completion from an eligible funded start, not necessarily an extension of that start. [W4](../replay-w4-neutral-reading/README.md) supplies the dispatch; its case list must agree with the register.
- [W5](../replay-w5-complete/README.md) separates the four original cone checks from the present hand references. [W9](../replay-w9-complete/README.md) distinguishes two active rows, higher activity with a three-cover and higher activity without one.
- The [W7 example](../replay-w7-four-star-61/PAPER-READING.md) is a 61-case subset. It does not replace the [full W6–7 entrance](../w67-hand-licences/README.md).
- [W23–25](../replay-w23-w25/README.md), [W34–35](../replay-w34-w35-link-normalised/README.md) and [W36](../replay-w36-portable/README.md) identify the relevant hand arguments, inputs and recorded calculations. A change of archive or reference is not a new numerical run.
- Use the full hypotheses for [W50](../replay-pilot-w50/WHOLE-INLET.md) and [W71](../replay-pilot-w71/WHOLE-INLET.md). Each proof needs genuine sources at the same actual prices.
- [W54](../replay-w54-complete/README.md#segmented-proof-record) combines 46 projections from 44 readers at 65,384 distinct original inputs. The [component record](../replay-w54-complete/component-proof-record.json) is not a report of an uninterrupted run of the current edition. The [height-five example](../replay-w54-h5-pilot/README.md) is not the whole argument.
- [W74](../replay-w74-neutral/README.md) has a separate G0 hand case. The [price evidence](../w74-mathematical-evidence/README.md) distinguishes 2,311 checks on the selected inputs from 305 earlier checks on matching mathematical inputs.
- [W115](../replay-w115-complete/README.md), [W121](../replay-w121/README.md) and [W128](../replay-w128/README.md) give the respective price records. W115 and W121 require renewed hypotheses at a changed marker. W128 argues directly at sixteen edges.
