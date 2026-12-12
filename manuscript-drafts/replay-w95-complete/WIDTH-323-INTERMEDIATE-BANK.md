# Worksheet 95 — the intermediate old-bank price also has at most ten edges

**Status: complete hand closure of width `(3,2,3)` when the designated
row pays a triangle and its actual old active bank satisfies
`eta<v_D(P)<f_D`.** Together with
[WIDTH-323-CONTINUATION.md](WIDTH-323-CONTINUATION.md), this closes every
`v_D(P)>eta` source for a triangle-paying designated row. It does not
close the remaining `v_D(P)<=eta` source.

This proof keeps the original marker prices, physical good sets and every
literal deletion. It uses no numerical infeasibility result and no
no-individual-`K4` theorem.

## 1. Statement and source

Use the genuine source

`D:R | A:P | C:Q | B:{h}; spare z`,

where `|R|=|Q|=3`, `|P|=2`, the two active labels are `D,A`, and `C,B`
are inactive. The actual maximum is

`max_g v_D(g)<eta=v_D(R)<f_D`.

All ordinary prices are positive, and each actual favourite marker
strictly exceeds the corresponding ordinary singleton prices. The source
is literal EFX, `A:P` and `C:Q` fund their actual owners, and there is no
complete EFX allocation or four-funded literal EFX partial. The maximum
for `D` ranges over all eligible partial allocations.

Choose a one-free attained source before width dispatch with the secondary
rank used in the other continuation notes: first maximize the two inactive
utilities' sum, then maximize `A`'s utility. All secondary moves below
preserve the actual packet `R`; it suffices to select among sources with
this same packet.

Assume

`eta<v_D(P)<f_D`,                                        (1.1)

and that `D`'s actual paid-pair graph contains a triangle. This triangle
is available for the designated row selected in Worksheet 95 because exact
physical cover three rules out two star books. No statement about another
independently selected source is used.

**Theorem.** Under these assumptions the physical union of paid ordinary
pairs has at most ten edges. In particular it cannot be the original
twelve-edge leaf.

The strict improvement `v_D(P)>eta` is what licenses the transfers below.
The bank is not declared funded at `D`. Whenever a recut gives `P` to `D`
and funded receipts to `A,C,B`, a literal-EFX recut contradicts the actual
eligible maximum instead of contradicting four funding.

## 2. Source facts that extend to the intermediate bank

Write `S=R+z`. Lemmas 1–4 of
[COFUNDED-TRANSFERS.md](COFUNDED-TRANSFERS.md) remain valid under (1.1),
with the following precise budget checks. They give

* `v_D(Q)<=eta`, `v_A(Q)<f_A`, `v_B(Q)<f_B`;
* every pair inside `S` or `Q` is globally cold;
* every triple `H subset S` satisfies
  `v_D(H)<=eta`, `v_A(H)<f_A`, `v_B(H)<f_B`;
* an actual `C` veto `T=M+z`, with `M` a pair in `R`, such that
  `v_C(T)>v_C(Q)>=f_C` and `v_C(R)<f_C`;
* writing `u=R\M`, `v_D(z)<=v_D(u)`;
* every actual triple-head of `Q+z` costs at most `eta` at `D`.

Here is the audit of the uses that formerly placed a funded bank at `D`.

In the minimal-demand escrow of Lemma 1, every head of the actual demanded
packet is paid from the budget `eta` at `D`. If `A` demands that packet,
the recut `D:P,A:H,C:Q,B:h` therefore buys those heads from (1.1), and
buys the old `Q` heads because they were affordable from `eta`. If the
captor is `C` while testing whether `A` funds `Q`, the recut
`D:P,A:Q,C:H,B:h` has the same `D` head bounds. Its other three receipts
are genuinely funded, and the escrow guarantees all their actual heads.
These are forbidden eligible strict improvements. The other captor
branches use no funding of `P` at `D`; their original proofs apply without
change. Thus the whole-room bounds in the first bullet hold.

For global pairquietness of `S`, a more expensive `D` pair inside `S`
already contradicts eligible maximality, so **each such pair costs at
most `eta`**, not just less than `f_D`. If `A` paid a pair `e subset S`,
`D:P,A:e,C:Q,B:h` is an eligible strict improvement: `A:e` buys `Q` even
whole from its proved coldness, while `D:P` buys the old `Q` heads from
`eta`; all new active heads are singleton heads. For an `A`-funded triple
`H subset S`, the same recut with `A:H` is legitimate because every
`D` pair-head of `H` has the stronger `eta` bound just proved. The
`D`- and `B`-triple contradictions in the old lemma use no funding of
`P` at `D`.

In the argument excluding `C` funding `R`, an `A`-demanded packet from a
head of `Q+z` has all heads paid from `eta` at `D`; consequently
`D:P,A:H,C:R,B:h` is again an eligible strict improvement. The other
minimal-demand branches remain exactly as written. Hence the true veto
is `T=M+z`, and the designated spare rank follows from the already
proved maximum among triples of `S`.

Finally, the proof of the `Q+z` head bound considers `Y=u+N` when
`z+N` is above `eta`. Its only added obstruction is an `A`-pair veto
`F=u+q>A(P)`. The recut `D:P,A:F,C:T,B:h` now contradicts eligible
maximality: `D:P` buys `T` even whole from `v_D(T)<=eta`, `A:F` is
funded and buys `T`'s globally cold pair-heads, and all other new heads
are singleton heads or are paid by the inactive funded rows. This
completes the adaptation of all six bullets.

Each occurrence of a three-funded-stock argument in these old proofs has
three genuinely funded ordinary recipients; none of those arguments is
being applied to underfunded `D:P`.

## 3. The second quadruple is globally quiet and has the same head bounds

Retaining either actual `C`-funded trio `Q` or `T` still excludes disjoint
paid pairs at the two distinct active labels: the retained trio has
globally cold heads, and both active pairs genuinely fund. The old bank
has only one payer, but nevertheless every physical pair `u+q`, `q in Q`,
is globally cold.

For a `D`-paid `u+q`, retain `A:P,C:T,B:h` to obtain four-funded EFX.
For an `A`-paid `u+q`, use

`D:P | A:{u,q} | C:T | B:{h}`.

Row `D` strictly improves on `eta` and buys `T` even whole from the first
section's bounds. The funded `A` pair buys `T`'s globally cold pair-heads.
Every other newly introduced head is a singleton, while the inactive
rows buy all ordinary pairs from their funding. Thus the second recut is
an eligible strict improvement. Both cases are forbidden.

Set `V=Q+u`. It is globally pairquiet. For every physical triple `H subset V`,

`v_D(H)<=eta`, `v_A(H)<f_A`, `v_B(H)<f_B`.                  (3.1)

Prove the `D` bound **first**. If it failed, `D:H,A:P,C:T,B:h` is a
strict eligible improvement or four funding. All incoming heads of `H`
are globally cold pairs and are bought by the unchanged funded outside
rows. At `D`, the old bank has singleton heads and `T` is bounded even
whole by `eta`.

The resulting `D` triple bounds also bound every pair inside `V` by
`eta`, by containment and positivity. If `A` funded a triple `H subset V`,
use `D:P,A:H,C:T,B:h`. The heads of both actual trios at `D` are now
bought from `eta<v_D(P)`. Row `A` buys the globally cold `T` heads, and
both inactive rows buy pair-heads. This is an eligible strict improvement.
If `B` funded `H`, the recut `D:h,A:P,C:T,B:H` is four-funded EFX:
the newly bare `D` buys both trios' globally cold pair-heads from `f_D`,
and the other heads are cold pairs or ordinary singletons. This proves
(3.1) with no unsupported `D` funding inference.

As before,

`v_C(u)<v_C(z)`, `v_A(z)<=min_{p in P}v_A(p)`.              (3.2)

The first follows by subtracting `M` from the true whole-room comparisons
for `R=M+u` and `T=M+z`. The second is the same one-good replacement of
the actual active pair `P` used in the original bank rank; all its new
heads are singleton heads, and the only changed peer strictly improves.

## 4. A strict actual spare-pair veto is still necessary

Suppose `A` bought every `z+q`, `q in Q`, from its old `P`.
Replacing `C:Q` by `C:Q-y+z` then preserves literal EFX and the same
`D:R`: its whole `D` value is at most `eta`; `A` buys its pair-heads
by the supposed guard; and `B` is inactive. Hence secondary choice gives
`v_C(z)<=v_C(y)` for every `y in Q`. By (3.2), `u` is `C`-cheaper than
each good of `Q`, so `Q` is `C`'s dearest actual triple-head of `V=Q+u`,
and `v_C(T)>v_C(Q)` buys every `V` head.

The two complete allocations

`D:P,A:T,C:V,B:h` and `D:P,A:V,C:T,B:h`

have every non-`A` comparison checked exactly as in Section 4 of
`WIDTH-323-CONTINUATION.md`. In particular `D:P`, although underfunded,
buys all `T` pair-heads and `V` triple-heads from their **eta** bounds
(3.1). Completeness does not require `D` funding. If either `A(T)` or
`A(V)` were at least `alpha=max_{p in P}A(p)`, give `A` the one of
larger whole value. It buys the other whole room and both actual bank
singleton heads. That yields complete EFX. Consequently both values
are below `alpha`.

With `beta=min_{p in P}A(p)` and `A(z)<=beta`, every head of `Q+z`
is then strictly below `alpha+beta=A(P)` at `A`. Appending `z` to the
old `Q` can therefore fail only at `B`: `D` buys its heads from `eta`,
`A` buys them as just proved, and `C` improves.

Let the actual `B` veto be `X=z+(Q-y)>f_B`; old `Q` is whole-cold at
`B`, so `B(z)>B(y)`. Put `U'=y+M`. The derived `C` rank gives
`C(U')>=C(T)>C(Q)`, so `U'` funds `C`. The pair-heads of `U'` are
affordable at `B` by replacing `y` with the dearer `z` in cold `S` pairs.
If `A` buys all `U'` heads from `P`, the ordinary rooms
`A:P,B:X,C:U'` are internally EFX and genuinely funded, a forbidden
three-stock. The `X` heads are bought at `A` by the supposed spare-pair
guard and the old cold `Q` pairs.

If `A` rejects a head, it is an actual mixed pair `F=y+m`, `m in M`,
with `A(F)>A(P)`. Use the direct partial

`D:P | A:F | B:X | C:{h}`.

Row `D` improves on `eta` and buys `X` even whole from the already proved
`Q+z` head bound; the new `A` head is a singleton. Row `A` improves on
its old bank and retains every `X` pair-head comparison. Both inactive
rows are funded and buy all pair-heads. Thus this is a forbidden eligible
strict improvement. No three-funded-stock claim about `D:P` was made.

The quiet spare-pair case is impossible. Fix an actual `q in Q` with

`v_A(z+q)>v_A(P)`.                                        (4.1)

Write `Q'=Q\{q}`. Formula (3.2) gives `A(q)>max_{p in P}A(p)`, so the
physical triangle on `P+q` is paid at `A`.

## 5. Paid-edge localization

The deductions of Section 5 of `WIDTH-323-CONTINUATION.md` now apply:

* Every bank-to-`Q'+u` pair is cold in both rows. At `A`, this follows
  by replacing its dearer `q` in the already cold pairs `q+y` and `q+u`.
  At `D`, a paid bank-y pair would be disjoint from the `A`-paid pair
  joining `q` to the other bank endpoint while retaining `C:T`.
* Hence `u` is isolated in the physical union. The `D` spare rank also
  makes every bank-z pair `D`-cold.
* `A` has no paid pair between `T` and `Q'`. For `t=z`, use
  `A(z)<A(q)` and cold `q+y`. For `t in M`, two paid pairs `t+y` and
  `z+q` would sum to at least `2f_A`, whereas regrouping as the two cold
  pairs `t+z` and `y+q` gives strictly less than `2f_A`.

Thus all paid edges lie in the triangle `P+q`, bank-to-`T` pairs,
`q`-to-`T` pairs, and possibly `D`-paid `T`-to-`Q'` pairs.

## 6. The necessary replacement for the co-funded count argument

Suppose `D` pays some `t+y`, with `t in T` and `y in Q'`. Since every
bank-y pair is `D`-cold, `t` is strictly dearer at `D` than either bank
atom. Therefore, for each bank endpoint `b`,

`v_D(b+t)>v_D(P)>eta`.                                    (6.1)

We do not claim these pairs are funded. Every other `D`-paid bank-to-`T`
edge is nevertheless absent: if `s in T\{t}`, the pair `t+s` is cold
inside `S`, and replacing the dearer `t` by either bank atom preserves
coldness.

Every `A`-paid bank-to-`T` edge also uses `t`. Otherwise let it be `p+s`
with `s!=t`, and let `b` be the other bank endpoint. The partial

`D:{b,t} | A:{p,s} | C:Q | B:{h}`

strictly improves `D` by (6.1). Row `D` buys `Q` even whole from `eta`;
row `A` is genuinely funded and buys `Q` even whole from its whole-cold
bound. All other new heads are singleton heads. The two inactive rows
retain funded receipts. Thus this is an eligible strict improvement or
four funding, impossible.

It remains to localize the `D` cross-pairs between `T,Q`. This is the
one place where the old proof's inference from `D(P)>=f_D` must be
replaced. Under (1.1), each of `P,T,Q` is a `D`-independent block, and
`u` is isolated. The assumed paid triangle of `D` must therefore use
one vertex from each block. Its `Q` vertex must be the special `q`,
because every bank-to-`Q'` edge is cold. In particular some `D`-paid
pair joins `T` to `q`.

The `D` graph between the two independent blocks `T,Q` is a star or
empty. An elementary threshold proof is enough: two disjoint paid edges
would, by choosing a dearest endpoint of their four goods, force a paid
triangle; a bipartite graph cannot contain that triangle. Thus all its
edges pairwise intersect, and a triangle-free pairwise-intersecting
two-set family is a star. There is an edge `t+y` with `y in Q'` and an
edge to `q!=y`; these force that star's centre to be the same `t in T`.

The whole physical union is consequently contained in the following
disjoint edge lists:

| Class | Maximum |
|---|---:|
| Triangle on `P+q` | 3 |
| `P` joined to `t` | 2 |
| `q` joined to `T` | 3 |
| `t` joined to `Q'` | 2 |
| **Total** | **10** |

## 7. The case with no `D` edge from `T` to `Q'`

In this case the combinatorial proof in Section 7 of
`WIDTH-323-CONTINUATION.md` is unchanged. For completeness, let `F_D,F_A`
be the two paid edge sets between `P,T`. Since bank-z is `D`-cold,
`F_D subset P times M`. No member of `F_D` can be disjoint from a
member of `F_A`, by retaining the actual `C` trio `Q`.

If `F_D` is nonempty and `A` has no bank-z edge, the union is contained
in the four pairs `P times M`. If `A` pays `p+z`, every `F_D` edge must
use `p`. Fix such an edge `p+m`; every `A` edge using the other bank
endpoint `b` must use this same `m`. The union is contained in the three
pairs `{p} times T` plus `{b,m}`, again at most four.

If `F_D` is empty, `A` cannot pay a matching of size two between `P,M`.
Such a matching would give `A(M)>=2f_A-A(P)`, whereas (4.1) gives
`A(z)>A(P)-A(q)`. Adding would make

`A(T)>2f_A-A(q)>f_A`,

contrary to the already proved whole-T coldness. A bipartite graph on
two bank vertices and two `M` vertices with no two-edge matching has
at most two edges. Including the two possible bank-z pairs still gives
at most four bank-to-`T` edges.

There are at most three triangle edges, three `q`-to-`T` edges and four
bank-to-`T` edges, hence at most ten in total. Together with Section 6,
this proves the theorem. No `D`-funding of the old bank was used. ∎

## 8. Exact remaining source price

For the original triangle-paying nominee, the existing co-funded theorem
and this theorem together exclude `v_D(P)>eta` in the twelve-edge leaf.
The remaining width `(3,2,3)` bank price must satisfy

`v_D(P)<=eta`.

Appending the true spare to the actual active pair gives the complete
map `D:R,A:P+z,C:Q,B:h`. Both inactive rows buy its new pair-heads, and
`A` improves. Thus failure must be a `D` veto. The old pair `P` is
bounded by `eta`, so some actual bank endpoint `p` satisfies

`v_D(z+p)>eta>=v_D(P)`.

For the other bank endpoint `b`, subtraction yields `v_D(b)<v_D(z)`.
These are exact necessary prices in the remaining branch. They do not
fund `z+p` at `D` automatically, and the preceding proof must not be
applied there by treating an eta-improving pair as a paid edge.
