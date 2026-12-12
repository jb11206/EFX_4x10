# Support census and signed-source checks

The [proof](../PROOF.md) and [finite reduction](../FINITE-DISPATCH.md) explain the hand assumptions and the quotient by physical relabelling. Run the following from this directory, using Python 3.12 with its standard library and assertions enabled.

```sh
python3 -I -S -B residual_census.py --verify
python3 -I -S -B signed_dispatch.py --verify
python3 -I -S -B isolated_source_types.py
python3 -I -S -B thin_source_join.py
```

1. `residual_census.py` checks the complete support enumeration against the [41-record catalogue](residual_supports.json). The narrower 39-record diagnostic is not the input to the next step.
2. `signed_dispatch.py` checks the sets of surviving charts in both orientations against the [dispatch ledger](dispatch_residuals.json). It reads [the earlier operator source](upstream_finite_dispatch.py) as bytes to verify its identity. It does not run that program or require its separate eight-edge input.
3. `isolated_source_types.py` checks the chart families used in Section 11 for `isolate-004`.
4. `thin_source_join.py` checks the four records used in Section 12. The common exchange in that section is the argument required here, not the alternative calculation mentioned in the historical script heading.

[The five surviving records](FIVE-RESIDUALS.md) have 72, 12, 9, 6 and 6 oriented charts, respectively: 105 in total. This is the output of the finite reduction. Its price implications require the two hand arguments in the proof. A chart is not evidence that the indicated prices exist.
