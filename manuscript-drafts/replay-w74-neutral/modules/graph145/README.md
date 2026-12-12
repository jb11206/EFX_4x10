# Worksheet 74 · graph 145

This component checks the nine-edge physical graph with core {0,1,2,7,8} and missing edge {7,8}, at the original selected positive, subset-generic prices. It assumes the genuine bad-profile, funding and one-free maximum/source inlets and the **original** no-individual-paid-K4 theorem. A clique in the edge union is allowed. The shifted first-clique calculation is not a proof of that original no-K4 premise. See the [conditional argument](notes/argument.md) and [licence for the price premises](notes/family-licence.md). This is not all of Worksheet 74 or an unrestricted EFX theorem.

From anywhere, with standard Python 3.10 or later and an absolute path to a **new**, nonexistent output directory below an existing parent:

```sh
python3 -IBS /absolute/kit/graph145/check-g145.py bind /absolute/output/g145-bind
python3 -IBS /absolute/kit/graph145/check-g145.py full /absolute/output/g145-full
```

Use a different new directory after any interruption. Do not use `-O`. Neither mode needs a checkout, network, installed solver, saved success file or historical cache. The standard library suffices; numerical search is disabled. The input set is sealed, so place no extra files in the component directory.

* **Bind** streams the eight archives, checks the labelled inventory, descriptors and all five physical/rational input files for each of the 788 sources, then writes `bind.json`. It does not replay proofs.
* **Full** runs the eight families in order: 499 (40), 498 (67), 474 (70), 496 (51), 467 (128), 466 (158), 346 (91), 464 (183). For each, the checker independently reconstructs the physical source roster and multiplicities and rechecks every saved rational and Boolean contradiction, the forty positivity premises and the exact physical guards. Each family writes its individual mathematical outputs to `family-ROW.json`. It then reconstructs all 151 necessary row masks and all 223,095 tuples outside the eight row orbits. The final `full.json` requires the physical tuple and witness hashes and all 788 live outputs to match; it is written only after that full invocation succeeds. A family report alone is not acceptance.

Only one family is expanded at a time (largest uncompressed input set: 61,051,891 bytes; allow additional space for reports, logs and filesystem overhead). This is not a RAM or runtime estimate. Paper reading is separate from the native computation.

The SMT terms, proof terms, exact integer multipliers and physical cuts are byte-identical to those used for the original comparison. Each neutral status descriptor keeps its original mathematical fields; only timing, an old source label and two administrative annotations have been removed. The full checker derives both a neutral input-bound roster and a comparison roster using the original status digests, from **the same fresh proofs**. Expected digests are comparisons only. No saved per-source verdicts are provided as proof inputs.

**Staging status:** input binding and historical output projection checked; a new full native execution of this neutral edition has not been certified here.
