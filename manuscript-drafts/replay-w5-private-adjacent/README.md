# Worksheet 5: the private-adjacent double-hybrid prices

This reader presents **four conditional price contradictions**, one for each possible double-hybrid overlap. “Private adjacent” describes the mathematics: the sole paid ordinary pairs are px at A and py at B, and C and D pay no ordinary pair. It is not shorthand for all of Worksheet 5, which also covers other zero-, one- and two-pair inputs.

## Why these are the four price inputs

At one positive generic marked market, assume no complete literal-EFX allocation and no four-funded literal-EFX partial. Use the genuine designated sources for A and B at those same prices. The [sparse-case proof map](hand/PRIVATE-ADJACENT-JOIN.md) gives the relevant passage from the original written proof. Each nomination produces its own pure funded trio and opposite funded hybrid, unless an actual cut fails. No identification of the two nominations' continuing owners, spares or marked prices is made. The hybrid owners are distinct by the opposite preferences at the actual goods. The [overlap argument](hand/PRO05-PRIVATE-ADJACENT-HYBRID-OVERLAPS.md) and [four-template proof](hand/PRO05-PRIVATE-ADJACENT-DOUBLE-HYBRID-CLOSED.md) specify the exact physical guards used by the arithmetic.

**The complementary exit is a hand argument, not a fifth tape.** In the [two-nomination dispatch](hand/PRO05-PRIVATE-ADJACENT-TWO-NOMINATION-DISPATCH.md), lines 65–83, if the three actual outside chooser tests do not all fail, a complete allocation is already available. If they all fail, apply the [reverse-append proof](hand/PRO05-PRIVATE-ADJACENT-FAILED-CUT-REVERSE-APPEND-CLOSED.md), lines 9–35, 38–52 and 54–90, at that one nomination. The original spare s goes to the original funded C-trio T, not to a newly cut room. A keeps its original X; the cold-tripod bound makes the enlarged T+s affordable to B and D on every physical deletion. This proves a complete allocation without requiring the deficient A receipt to become funded. The four tapes below exclude the other alternative; they neither certify this hand argument nor prove the common-source theorems.

## Earned native results

Every case independently rebuilt its physical clause catalogue at the original input and checked exact integer cancellations and positive reverse unit propagation to the empty clause. The two numerical modules and four compressed certificates under `source/` are unchanged. Below, “used” denotes selected physical clauses, not the number of feasible markets or allocations.

| Cone | Generated | Used | Bills | Positive RUP | Raw output |
|---|---:|---:|---:|---:|---|
| 0 | 3,258 | 100 | 311 | 397 | [cone 0](results/cone-0.stdout) |
| 1 | 3,282 | 105 | 404 | 519 | [cone 1](results/cone-1.stdout) |
| 2 | 3,309 | 40 | 27 | 28 | [cone 2](results/cone-2.stdout) |
| 3 | 3,305 | 167 | 530 | 638 | [cone 3](results/cone-3.stdout) |

The [result record](results/FOUR-CONE-RECORD.json) binds the SHA-256 of each exact raw output. Its first line is printed by the original native checker; the second records the isolated reviewer’s check of the generated catalogue count and final clause identity. Each underlying worker exited zero with empty stderr. These were **four separately isolated executions**, not one uninterrupted execution of this new reading edition.

## Check the files or rerun the original arithmetic

From this reader's root, use Python 3.10+ with the standard library. `python3 -IBS check-reader.py` checks the local file identities, written links, four result roles and expected native output. It does **not** execute a price proof. To run all four original price checks, keep the six files of `source/` together and use:

```sh
set -C  # refuse to overwrite an existing output
OUT=../four-cones.out
python3 -IBS source/double-hybrid-replay.py > "$OUT" &&
  cmp "$OUT" results/native-four-expected.stdout
```

Set `OUT` to a fresh output file outside this reader. Do not use optimised Python or the proof-construction option `--compact`; reconstruction from untrimmed search output is not needed or included. The [source record](SOURCE-CUSTODY.json) gives the original carrier identity and the small editorial adjustments to the hand-reader material. No earlier research checkout, path, service, solver or saved result is an input to the native proof.
