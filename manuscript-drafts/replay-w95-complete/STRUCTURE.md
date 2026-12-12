# Worksheet 95 — structural working notes

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

## Scope and status

This note concerns only the twelve-edge, exactly-two-active, triangle-bearing,
minimum-vertex-cover-three leaf. It does not establish an EFX obstruction or a
whole-leaf exit. The genuine attained-source hypotheses remain to be used.

## Threshold graph facts

For one observer, write the ordinary values in nonincreasing order
`w_1 >= ... >= w_9` and its favourite budget as `f`. Its paid graph contains
`ij` exactly when `w_i+w_j >= f`.

1. If two disjoint pairs are paid, the graph contains a physical triangle.
   Indeed, choose a dearest endpoint `a` of the two paid pairs, and let `bc`
   be the paid pair not containing it. Both `ab` and `ac` are paid, because
   `w_a >= w_b,w_c`. Thus `abc` is a triangle.
2. A triangle-free paid graph is a star (or has no edges). To see this, the
   preceding observation excludes disjoint edges; a pairwise intersecting
   family of two-element sets is a star or a triangle, and the latter is
   excluded.
3. If the paid graph has no `K4`, the two highest-valued goods meet every
   paid edge. Otherwise a paid edge `ij` avoids them, and the two highest
   goods together with `i,j` make a paid `K4`: each of their cross-pairs
   dominates `ij` coordinatewise, as does the pair of highest goods.
   Consequently the union of two such row graphs has a cover of size at
   most four. The no-individual-`K4` premise must be justified separately
   before this consequence is used at the genuine marked source.
4. In the specified case, at least one of the two active rows has a paid
   triangle in its own book. Otherwise both row books are triangle-free
   and hence stars by item 2. Their two centres would cover the entire
   physical graph, contrary to the exact minimum cover size three.

## Why purely geometric emptiness is not available

There is an explicit real-price instance with exactly the specified physical
and activity data, even with no individual paid `K4` and no physical `K4`.
This is only a price-support example, not a genuine bad source.

Take ordinary goods `a,b,c,d,e,f,g,k,l`, and favourite `h` with value 100 in
every row. The two active rows have the following ordinary values:

| row | a | b | c | d | e | f | g | k | l |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 85 | 55 | 46 | 20 | 20 | 20 | 20 | 20 | 20 |
| B | 20 | 5 | 5 | 90 | 20 | 20 | 20 | 5 | 5 |

Give each of the two remaining rows ordinary values `1,2,...,9`, in the
displayed order. These rows pay no ordinary pair. All ordinary goods are
strictly cheaper than `h` for every observer.

The `A` book consists of all eight pairs incident to `a`, and the extra
pair `bc`; there are nine edges. The `B` book consists of
`ad,de,df,dg`; its intersection with the `A` book is exactly `ad`.
Thus the physical graph has twelve edges:

`E = {ax : x != a} union {bc,de,df,dg}`.

The set `{a,b,d}` is a cover. Every cover of size at most two must contain
`a`, because otherwise it must contain all eight neighbours of `a`.
After removing `a`, the disjoint edges `bc` and `de` show that at least
two further vertices are needed. Hence the minimum cover is exactly
three. There is a physical triangle `abc`. The residual graph after
deleting `a` has no triangle, so the physical graph has no `K4`; neither
row graph therefore has a `K4`.

Every funding/nonfunding comparison and favourite comparison above is
strict, with positive margin. Hence the same support and activity persist
under sufficiently small generic positive perturbations. This does not
claim that these profiles fail EFX or that they possess the prescribed
bad-source attainment structure.

## Failed shortcut and exact next step

The proposed shortcut “two active threshold graphs + twelve edges + a
three-cover is impossible” fails by the explicit support above. Adding
the no-individual-`K4` or no-physical-`K4` condition does not repair it.

The exact next step is to exploit the genuine simultaneous-marker
attained one-free source, with real deficient and continuing owners, to
exclude these support shapes or to build literal EFX exits. The
triangle-free shared-least-spoke theorem cannot be cited to do this:
its statement explicitly leaves triangle-bearing graphs outside scope.
