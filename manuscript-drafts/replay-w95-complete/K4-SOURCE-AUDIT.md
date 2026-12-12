# Worksheet 95 — individual four-cliques and source compatibility

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

**Status:** a proved direct reduction, plus an audit of an existing reusable
theorem. This file does not independently replay the original no-K4
certificates and does not claim that the direct reduction alone excludes K4.

## Direct reduction using only the current source

Nominate active row `A`. Write the genuine one-free source as
`A:R, B:P, C:Q, D:{h}; spare z`, where `B` is the other active row,
`C,D` are inactive, and `S=R union {z}`. The active-appointed source
analysis gives exactly

`(|R|,|P|,|Q|)=(2,2,4),(2,3,3),(3,2,3)`.

Every pair in `S` is cold at `A`, because a funded pair there could
replace `R` and create four-funded literal EFX stock. Every pair in
`Q` is cold at `A`, because `Q` has at least three goods and the
original literal EFX heads are bounded by `eta_A<f_A`. The same
holds for `P` when `|P|=3`.

If `A` pays a physical four-clique `H`, these observations immediately
exclude width `(2,3,3)`: each of the three ordinary compartments
`S,P,Q` could contain at most one of the four clique vertices.

At width `(2,2,4)`, `S` and `Q` each contain at most one clique vertex,
so `P` contains two and is itself `A`-paid. The source append to the
trio `S` has an actual strict veto by the other active keeper `B`;
let its veto pair be `e subset S`, with `v_B(e)>v_B(P)`. Then

`A:P, B:e, C:Q, D:{h}`

is a four-funded literal EFX partial: the two changed owners increase
their utilities and hence retain all comparisons to `Q`; all other
new heads are ordinary singleton or empty heads. This excludes that
width too.

Consequently a paid four-clique in the appointed row forces exactly

`|R|=3, |S|=4, |P|=2, |Q|=3`,

and its four vertices split as `|H intersection S|=1`,
`|H intersection P|=2`, `|H intersection Q|=1`. In particular the
actual old pair `P` is genuinely funded at both active rows.

The argument above is a reduction, not an exclusion. At this last
width, append heads are triples. A strict veto can be by an inactive
tripod holder, so the pair-veto swap used at width `(2,2,4)` cannot be
silently repeated.

## Existing original-price no-K4 theorem

The [original-price theorem](../../frontier-package/original-no-k4/README.md) combines hand arguments and finite checks.
The [case licences](../../frontier-package/original-no-k4/CASE-LICENCES.md) describe the source-to-chart implications.

The stated theorem assumes positive additive ordinary prices, distinct
ordinary subset sums, genuine marker genericity, a strict common
favourite, no complete literal EFX, no four-funded literal EFX partial,
and an actual attained designated one-free source with peer Pareto
terminality. It concludes that no actual row pays a physical K4.

It explicitly allows exactly two active rows. Its displayed proof does
not assume a pair-count cap, an old no-K4 conclusion, a relowered marker,
funding of the padded deficient room, or absence of ordinary subset
values between `eta` and the actual marker `f`. The theorem works
at actual original prices, whether or not these already are the
simultaneous upper marker.

The exhaustive branches are:

1. one row has two distinct paid K4s (ten charts, with the actual K5
   special case handled by the paid-pair escrow);
2. after same-row uniqueness, exactly one actual clique actor
   (five charts);
3. at least two actors, all with the same physical K4 (fifteen charts);
4. distinct actual K4s whose union has five goods (seventy-five charts);
5. distinct actual K4s whose union has at least six goods (hand proof).

The local audit page explicitly repairs the historical assertion that
the distinct-clique branches needed a third active row. The near case
uses only the conditional statement that any outside-row paid pair
lies in the five-good union. The remote case derives that only the
two clique actors are active and then contradicts the genuine source.

## Secondary maximisation: what follows from the current source

There are finitely many actual physical one-free eligible allocations.
Fix the appointed deficient row and its attained physical room `R`.
Among the nonempty family of such one-free sources, choose one
maximising the sum of the three other owners' actual utilities. This
source admits no modification which

* remains a one-free eligible allocation with the same deficient room,
* weakly increases every other owner's actual utility, and
* strictly increases at least one of them.

This is an elementary finite maximisation, changes no prices, and
chooses no sources for other nominees jointly. By ordinary subset
genericity, another room having the same deficient value is the same
physical room anyway.

This only proves Pareto terminality **among one-free sources**. It
does not prove terminality among all eligible partials with arbitrary
numbers of spare goods. The latter would need an additional theorem.
The [case licences](../../frontier-package/original-no-k4/CASE-LICENCES.md) use peer Pareto terminality for
literal spare-for-held-good substitutions, which preserve one-free
width. Appending the spare is instead a complete-allocation exit, and
an increase of the deficient utility uses the actual global eligible
maximum. No displayed peer-only Pareto argument reduces the number
of allocated goods. That source discipline should be retained in a
replay or a full import of the theorem.

## Exact evidence required for importing the whole theorem

The archived proof data are

[the shared 105-chart archive](../replay-shared-no-k4/original-k4-105-exact.tar.xz)

with published SHA-256

`3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2`.

The published local replay, after checking that archive hash and
extracting into a fresh directory, is

```sh
sha256sum -c SHA256SUMS
python3 -I -S replay_all.py
```

The stated source implication is the actual physical classification
and per-clause licence proof above. Exact signed integer cancellations
and Boolean propagation close the finite chart conditionals; arithmetic
replay alone would not justify missing original-price premises. The
four exact portfolios total 105 charts, and the remote branch is a
separate hand proof. No Lean execution is needed for that replay.

The present argument checks the displayed hypotheses only. The later
[scope check](SCOPE-AUDIT-CONTINUATION.md) records the separate replay
of the archive.

## Conditional structural normal form after importing no-K4

For any individual active row, order ordinary goods by nonincreasing
value, and let its top two be `u,v`. If a paid pair avoids both,
upward replacement makes a paid K4 on that pair and `u,v`.
Consequently under no-K4 the pair `u,v` covers the row graph. All
remaining vertices form an independent set; a remaining neighbour
of `v` is also a neighbour of `u`. Thus every nonstar row book has
the physical form

`{uv} union {ux : x in U} union {vx : x in V}`,

where `V subset U subset I minus {u,v}` and `V` is nonempty.
Stars are the remaining triangle-free books. This gives an exact
finite support parametrisation, but does not itself supply the
actual-price EFX exits required in the residual Worksheet 95 leaf.
