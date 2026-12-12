# Worksheet 74: evidence for the selected sources

All 2,616 price cases are covered. The selected checkers ran 2,311 matching-two cases. For the remaining 305 matching-three cases, earlier exact checks apply to the same mathematical inputs, as verified case by case. This was not a single uninterrupted run of all 2,616 cases.

The [result](RESULT.json) records the two evidence grades separately. The matching-two calculation includes 1,279 cases on graph 92, 244 on graph 137 and 788 on graph 145. The eight graph-145 families and the separate physical check cover all 223,095 remaining tuples, with none left. The graph-0 argument, the general 105-case prerequisite and the separate five-case prerequisite were checked independently of the price-case count.

The [matching-three register](matching-three/README.md) explains which earlier results apply to the selected inputs and lists the original and selected fingerprints. No new matching-three price run is claimed. These records concern Worksheet 74 only, not the entire four-agent theorem.

To check the summary and its matching-three register offline, use an unoptimised Python 3.9 or later:

    python3 -IBS inspect.py

This checks saved evidence identities and their scope. It does not run the 2,311 matching-two cases or the 305 matching-three cases again.
