# Read the proof in this order

The worksheet numbers are not the order of the argument. Start with [the proof map](../paper/efx-four-ten.md#proof-map-the-outer-branches-and-the-finite-partition); use the [written assembly](W129-PROOF-ASSEMBLY.md) to see what each step must deliver.

1. **Different favourite choices.** If two agents can choose different weak favourites, W1 gives a complete EFX allocation at those prices. The four possible multiplicity patterns are branches of that one theorem, not four terminal worksheets.
2. **A common favourite and a funded partial allocation.** W2 gives a complete allocation if a partial EFX allocation already gives every agent at least its own value of the favourite. The complete allocation may be different. Read [paper §3](../paper/efx-four-ten.md#what-the-four-funded-branch-needs) and the [W2 router and evidence](replay-w2-neutral-reading/README.md).
3. **The remaining common-favourite case.** Suppose neither exit exists. W3 selects new prices for the common favourite at which both failures persist. At this single profile each nominated agent has its own attained maximum with one spare good. Only now does W4 form the graph of funded ordinary pairs, retaining *who pays each pair*, and route it to a terminal. The [foundation readers](FOUNDATIONS-READER.md) give the hand proofs and identify the finite inputs they use.

**Read the terminal families by the number of distinct paid pairs**, not the number of certificates. The [dispatch proof](replay-w4-neutral-reading/proof/DISPATCH.md) and [exact predicates](replay-w4-neutral-reading/case-scopes.json) govern admission; this is a reading order.

| Paid pairs | Family and route |
|---|---|
| 0–4 | W5 treats zero to two edges; W6 treats the three-edge shapes; W7 treats the four-edge shapes. |
| 5 | W13–36: stars, triangles with two extra edges, diamonds and the unbalanced double-star. W36 takes the complement of the full W13–35 predicates, not just unnamed graph shapes. |
| 6–8 | W37–67: split by active payers, then star/nonstar or triangle cover size. At seven edges the four-clique with a pendant edge (W54) and the nested adjacent graph (W55) have separate inlets. |
| 9–14 | W68–115: distinguish two from at least three active payers, then triangle-free versus the triangle cover classes. The [six-case hand proof](../paper/efx-four-ten.md#six-cases-with-one-hand-proof) excludes the two-active triangle-free branch once for all six counts. It does not prove the other branches. |
| 15–16 | W116–128: only triangle-bearing graphs remain. At sixteen edges no two-vertex cover is possible. In the at-least-three-active three-cover branch, W124–126 handle the three recognised sponsor patterns; W127 excludes their complement, not the patterns themselves. |
| 17–36 | Return to W8–11 for 17, 18, 19 and 20 edges respectively. W12 treats the entire 21–36 band. |

**Hand proof or certificate?** The [eight-spoke proof](whole-eight-spoke/PROOF.md) applies to W58 and W59 without separate numerical cases. The [W23–25 double-star](W23-W25-DOUBLE-STAR.md) also shares hand reasoning, but its three central-edge payer choices require distinct certificate branches. W74’s [evidence record](w74-mathematical-evidence/README.md) distinguishes new checks from earlier checks on equivalent mathematical inputs. A shared proof, a case label and a successful numerical check are not interchangeable.

Finally return to the [assembly’s limiting step](W129-PROOF-ASSEMBLY.md#returning-to-arbitrary-nonnegative-prices): a recurring complete labelled allocation retains every physical deletion inequality, including for a good worth zero. The [evidence index](REVIEW-EVIDENCE.md) records the scopes checked; neither that index nor this page is a replay of the whole proof.
