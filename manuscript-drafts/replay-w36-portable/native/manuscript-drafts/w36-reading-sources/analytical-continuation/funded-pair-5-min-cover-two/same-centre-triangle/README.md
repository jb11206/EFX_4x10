# Exact-five triangle with two leaves on one vertex

**Whole graph excluded.** The ordinary funded-pair keys are `ab, ac, ax, ay, bc`, canonically `01 02 03 04 12`. This is not the split-leaves triangle. All **642** actual physical source cases and the independent exhaustive geometry join passed a fresh solver-free replay.

The original-price proof assumes positive subset-generic strict common-favourite prices, at least three actual pair-active rows, and neither complete literal EFX nor a genuine four-funded partial. It does not assume simultaneous Γ normalisation, a paid padded source, or distinct bank sponsors. The proof closes higher stages before relying on them. Only the explicitly audited original-price successor proofs [G03](../../../SELECTED-SOURCE-MAP.md#source-97), [G06](../../../SELECTED-SOURCE-MAP.md#source-98), and [G21](../../../SELECTED-SOURCE-MAP.md#source-99) are used. The independent join checked 164,861 literal words, 171,764 integer cancellations and 272,028 RUP steps. This is hand source reasoning plus exact certificates, not Lean.

## Replay

```sh
cat exact-five-TSL-whole-graph.tgz.part-* > exact-five-TSL-whole-graph.tgz
printf '%s  %s\n' 0a317b7565b9d13a2e10c4258fb2ae59601867175b5f429f31bae995dfe14a2d exact-five-TSL-whole-graph.tgz | sha256sum -c -
tar -xzf exact-five-TSL-whole-graph.tgz
cd exact-five-TSL-whole-graph
sha256sum -c SHA256SUMS && ./replay.sh
```

The archive contains the hand licences, exact-set geometry checker and selected dependency order. A [separate checked proof of the final maximum-four chart](../../../SELECTED-SOURCE-MAP.md#source-100) uses only its actual source and no graph successor. To replay it, check SHA-256 `14ef2204ae50643f999c662b3adf2ac90c9b8c3e9fb54af9309a70488eefd037`, then extract and run `sha256sum -c SHA256SUMS && python3 -B replay.py`.

This leaves the [diamond](../diamond-triangle/README.md) as the only remaining five-pair shape in the normalised route. Neither the entire exact-five tier nor unrestricted 4×10 has been closed.
