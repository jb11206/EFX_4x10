# Eight funded pairs, a triangle, and minimum cover three

This worksheet checks the stated eight-pair case for at least three active rows at the original selected marker. It covers all 54 required labelled physical graph scopes after the graph and source exclusions, with no assumption of a generic intermediate-price gap.

From a fresh local copy, with Python 3.12+, Node.js, a POSIX shell and standard Unix utilities:

    python3 -ISB replay-all.py

To replay independently selected graphs, add one or more `--graph ID` options. The wrapper authenticates everything it runs. Graphs 139 and 140 are supplied with the lower-memory verification options, bound by exact manifest and member-byte comparison to the same original graph inputs. Do not add the totals of overlapping subchecks.

To read the proof without rerunning it, restore the materials into a new directory and open the proof:

    python3 -ISB restore.py --directory W66-reader

Read W66-reader/PROOF.md alongside the common original-price no-individual-clique and attained-source results in the companion. The [exact scope register](CHECKED-ORIGINAL-SCOPES.json) binds independently completed original checks; the [audit notes](AUDIT.md) explain what was reproduced. This is a computer-assisted exact leaf, not an end-to-end Lean result.
