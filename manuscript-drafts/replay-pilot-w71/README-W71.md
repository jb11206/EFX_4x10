# Nine funded pairs: two active agents and vertex-cover number three

This bundle checks one case of the four-agent, ten-good proof. The fixed original market has exactly nine funded physical pairs, exactly two pair-active agents, a triangle, and a minimum physical vertex cover of size three. The stand-alone executable checks the finite proof at its stated mathematical interfaces. The selected-market reduction, the original no-K4 and source licences, and the funded completion argument belong to the surrounding manuscript; the run does not re-prove those results or check the unrestricted theorem.

Run with Python 3.12 or later and a new or empty output directory outside the bundle:

```sh
python3 -I -S -B replay.py /path/to/empty-output
```

The program uses the standard library. It requires neither an existing checkout nor network access, Lean, solver software, or GitHub Actions. It regenerates the physical source atlas, checks the 100 original books covered by retained proofs, then checks 77 exact price kernels and their source maps for 38 further whole books. The final coverage check tests disjointness and equality with all 138 original books. Individual logs and the final JSON summary are in `replay-logs/`.

The expected final line starts `PASS COMPLETE ORIGINAL PRO071`. The exact verification includes the original labelled source and physical deletion tests; the Boolean contradiction and integer price cancellations are checked afresh, not read from a saved transcript.
