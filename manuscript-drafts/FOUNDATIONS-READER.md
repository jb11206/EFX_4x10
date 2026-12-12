# Read the four foundations

These are four different implications, not four numerical tests for unrestricted EFX. Start with the written arguments. A numerical tape verifies a conditional price calculation; it does not establish the physical input or the hypotheses of the next worksheet. The [version record](FOUNDATIONS-VERSIONS.json) identifies the reading editions and their precursors. The precursors are not required inputs.

### 1. Different weak favourite choices → complete allocation

Open the [W1 reader](replay-w1-complete/README.md). Extract [its archive](replay-w1-complete/OUTER-W1-final.tar.xz) into a new directory, keep its subdirectories together, and read `OUTER-FAVOURITES.md`. The weak favourite representatives are fixed *before* perturbation. The four strict multiplicity patterns use different arguments. External theorem inputs are the complete-EFX theorem for three monotone rows with at least one additive row (Akrami et al.) and the four-agent/eight-good theorem (Alkassar, Fouz and Mehlhorn), as cited in the packet.

- **Required finite price evidence:** in `w1-pair-offer/three-corners/`, read `ORIGINAL-BRIDGE.md` with `Bx.json` (signed tree), `Aa.json` and `Ay.json` (cancellations and unit proofs). None substitutes for another.
- **Corroboration:** the two implementations of the 2+2 cut check reproduce a result also proved in `two-favourite-pairs/CUT-HAND.md`. The full driver invokes them: from the extracted root run `python3 -IBS check-w1.py` with Python 3.10+ and a C++20 compiler supporting unsigned 128-bit integers (`c++`, or set `CXX`).

### 2. A common favourite and an actual four-funded seed → complete allocation

Open the [W2 reader](replay-w2-neutral-reading/README.md), extract [its proof and numerical inputs](replay-w2-neutral-reading/W2-NEUTRAL-READING.tar.xz) into a new directory and read `ROUTER.md`. It supplies the seed-preserving perturbation, fixed priorities and original-price licences, including the corrected H,H,D,K word. It identifies the public three-agent EFX and partial-improvement inputs. The complete allocation need not retain the seed utilities. W1 and W3 are not inputs.

- **Required:** three pair-offer tapes (dense, sparse, source-first) and four genuine outside-first tapes (Q/S second or P second, each high/low). The dense tape also needs its backwards dependency check: only seven of its twelve rosters contribute, and all their triple heads must be in the 22 licensed physical pairs.
- **Corroboration:** the eighth tape, genuine source-first, independently checks a branch already proved by hand. The [cold acceptance record](replay-w2-neutral-reading/COLD-ACCEPTANCE.json) gives all eight outputs on the earlier edition. The [edition comparison](replay-w2-neutral-reading/READING-PROVENANCE.json) identifies the unchanged tapes and checkers. It is not a new numerical run.
- **Run:** on Linux with Bash and Python 3.12+, from the extracted root follow its `README.md`: run `python3 -IBS mixed-funded-structure/check_words.py`, then `python3 -IBS check-router.py`, then `bash replay-w2.sh /absolute/new-output-directory`. Choose a nonexistent output path outside the extracted tree, with an existing writable parent. The native transcript is `replay.stdout.log` in that output directory.

### 3. A common-favourite obstruction → one selected bad marker

Extract the [W3 archive](replay-w3-complete/W3.tar.xz) into a new directory. Read `PROOF.md` and `MIXED-ALTERNATIVE.md`. W3 assumes neither a complete allocation nor a four-funded partial exists. All four nominees have attained one-free witnesses at the **same** selected marker; their physical owners need not agree. W3 uses the public three-agent results cited there and the supplied weaker 3+1 *complete-or-four-funded* alternative, not W1’s complete terminal tapes or W2’s numerical package. **No price tape.** From the extracted root with standard-library Python 3, `python3 -IBS check.py` runs the corroborating repair and cycle controls; these do not prove attainment or the price bounds.

### 4. At that marked source → activity, sponsorship and case dispatch

Start with [W4’s neutral solution](replay-w4-neutral-reading/SOLUTION.md) and the three linked proof modules. W3 supplies the attained sources; W2 rules out a genuine four-funded exit in the bad case. W4 proves the actual activity split, a distinct-sponsored matching somewhere when disjoint paid keys exist, and dispatch at that same source. The [dispatch proof](replay-w4-neutral-reading/proof/DISPATCH.md) gives the physical tests; the [case register](replay-w4-neutral-reading/case-scopes.json) lists the four foundation records, 124 terminal predicates and the separate W129 assembly row. Assigning a case does not discharge it. **No price tape.** With standard-library Python 3, from the [neutral W4 reader directory](replay-w4-neutral-reading/README.md), `python3 -IBS check-w4-geometry.py` supplies optional finite geometry and ordered-recognition checks.
