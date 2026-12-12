# Exact-sixteen mixed opponent charts

These are the final two-hole mixed near-triangle charts in
the no-three-cover wing. SOURCE-MAP.md traces the physical
old owners, strict valuations and literal guards. The exact
replay uses only standard-library Python; neither a solver
nor an automated repository workflow is included.

```sh
sha256sum -c SHA256SUMS
python3 -I -B check.py
```

The cold archive checks 105 physical charts, 912 retained
literal witness words, 19,383 exact integer cancellations,
and 24,512 RUP clauses. This is not Lean, the earlier
one-hole tape, or a result for three-cover graphs.
