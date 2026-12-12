# Worksheet 95 — one source choice and the mixed-veto whole-room bound

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

**Status: rigorous additional reduction, not whole-leaf closure.**
This continues `WIDTH-233.md` at its original prices and actual physical
rooms. In particular it proves, at a licensed secondary choice of the
source, the previously missing bound `D(Q)<=eta` in the mixed
`H=P-p+z` branch. It does not assert that a quartet test always succeeds.

## 1. A single compatible secondary choice

Fix an active nominee `D` and its actual attained maximum `eta`.
Among its one-free attained representatives with its physical deficient
room `R` fixed, first maximise the **sum of the utilities of the two
inactive labels**, and then maximise the utility of the other active
label. The two inactive labels are fixed by the paid books; their
utilities are included whether a label holds ordinary goods or `h`.
This is a lexicographic maximum of a nonempty finite set. Make the choice
**before** dispatching by room width, bank funding, or the identity of
the inactive continuing owner.

The original source interface supplies at least one such representative.
Restricting to its fixed attained `R` does not lower `eta`; ordinary
subset genericity also implies that every receipt attaining that same
designated value is the same physical set. No prices or markers change.
The chosen source is peer Pareto maximal: a one-free substitution fixing
`R`, weakly improving every peer and strictly improving one, increases
one of the two displayed objectives. Thus all the single-peer
substitution exclusions in the saved cofunded proof remain licensed by
this choice. The primary objective additionally forbids a strict
inactive-utility improvement even if the funded active peer loses value.

Suppose this source has width `(2,3,3)` and name its actual rooms

`D:R={a,b}, A:P (a triple), C:Q (a triple), B:{h}; spare z`.

The checked reductions in `WIDTH-233.md`, Sections 2–5b, apply to this
actual source. In particular, with `S=R+z`, there is a maximum-value
physical `A` pair `e subset S` with

`A(e)>A(P)>=f_A`.

Every triple of `P+z` has `D` value at most `eta` and `B` value below
`f_B`. The append to `P` has an actual `C` veto triple

`H subset P+z`, with `C(H)>C(Q)>=f_C`.

Also `B(Q)<f_B`. All these statements are at the same chosen source.

## 2. The real spare is no dearer than any old active-room good at A

For every physical `p in P`,

`A(z)<=A(p)`.                                                   (2.1)

Otherwise replace `A:P` by `A:P-p+z`, leaving `D:R,C:Q,B:h` fixed.
This remains a one-free partial: the new spare is the actual good `p`.
The `A` receipt strictly improves, stays funded, and retains its old
outgoing head comparisons. The designated row buys every pair-head of
the new `A` triple: that pair is a subset of a triple of `P+z`, whose
whole `D` value is at most `eta`. Both inactive funded rows buy all
ordinary pairs. Every remaining comparison is unchanged, and the head
of bare `h` is empty. This is a one-free attained source with the same
inactive-utility sum and a strictly larger `A` utility, contradicting
the secondary objective. This proves (2.1).

Consequently, whether `H=P` or `H=P-p+z`,

`A(H)<=A(P)`.                                                   (2.2)

This is an actual receipt comparison, not a conclusion from funding.

## 3. A physically disjoint funded bank in both veto branches

Put `T=I minus (H union Q)`. It is a triple.

* If `H=P`, then `T=R+z`; put `E=e`.
* If `H=P-p+z`, then `T=R+p`. If `z` is not in `e`, put `E=e`.
  Otherwise put `E=(e minus {z}) union {p}`.

Thus `E` always is a physical pair in `T`, disjoint from both `H` and
`Q`. In the mixed branch, (2.1) pays for the **actual** substitution of
`p` for `z`. It follows that

`A(E)>=A(e)>A(P)>=A(H),                                         (3.1)`

and `E` buys all original `Q` heads at `A`, because `A(P)` bought them.
Also

`D(T)>eta`,                                                    (3.2)

since `T` consists of `R` and one positive ordinary good, either `z`
or `p`. No claim that `T` funds `D` is needed.

## 4. The whole-Q bound now holds in the mixed branch as well

At this source,

`D(H)<=eta` and `D(Q)<=eta`.                                   (4.1)

The first is the previously checked `P+z` triple bound. To prove the
second, suppose `D(Q)>eta` and use the exact partial word

`D:Q, A:E, C:H, B:{h}`.                                       (4.2)

The three ordinary rooms are disjoint; their sizes are `3,2,3`, so
one ordinary good remains free. At `D`, the new receipt strictly
improves, buys every `H` pair-head from `D(H)<=eta`, and buys the
singleton heads of `E` because `eta` exceeds every ordinary singleton.
At `A`, (3.1) preserves every old `Q` head and buys `H` even whole.
Both inactive rows are funded and buy every ordinary pair-head.
The bare favourite has only its empty head. Thus (4.2) is literal EFX,
the other three rows fund, and `D` strictly exceeds its actual maximum.
If the new receipt funds `D`, it is forbidden four funding; otherwise
it is a forbidden eligible improvement. This proves (4.1).

The physical replacement defining `E` is essential: the original `e`
may contain `z`, which belongs to `H` in the mixed branch. Word (4.2)
never allocates that same good twice.

## 5. The second inactive-rank consequence

Define the actual largest pair-head of `H` at `A` by

`m_A(H)=max_{g in H} A(H minus {g})`.

Then

`A(Q)<max(f_A,m_A(H))<=A(P)<A(E)`.                             (5.1)

If the first inequality failed, the partial word

`D:R, A:Q, C:H, B:{h}`                                        (5.2)

would be a one-free attained source with the same fixed `R`.
It is physically disjoint in either branch: the spare is `z` when
`H=P`, and it is `p` when `H=P-p+z`. Row `A` funds `Q`, buys every
`H` pair-head by the assumed comparison, and buys the singleton heads
of `R` from funding. Row `D` buys the original `Q` heads and the new
`H` heads from `eta`. Both inactive rows are funded and buy every
pair-head. Thus (5.2) is literal EFX. It strictly increases `C`'s
utility while keeping `B`'s fixed, contradicting the primary secondary
objective. The subsequent weak inequality in (5.1) follows from
`f_A<=A(P)` and (2.2); the last follows from (3.1).

The unified conclusion is therefore a real paid pair `E` and two
disjoint real `C`-funded trios `H,Q`, with

`C(H)>C(Q)>=f_C`,

`D(H),D(Q)<=eta<f_D`,

`A(H),A(Q)<A(E)`,

`B(H),B(Q)<f_B`,

and complementary triple `T` containing `E` and satisfying (3.2).
The inequalities at `A` are bank bounds; they do not in general say
that `H,Q` are below the marker `f_A`.

## 6. The quartet test extends to the mixed branch

For any actual `D`-paid cross pair `d={x,y}`, with `x in H,y in Q`,
put `U=(H union Q) minus d`. Then

`C(U)=C(H)+C(Q)-C(d)>f_C`,

because inactive `C` pays no pair, while both trios fund; and

`D(U)<=2eta-f_D<eta`.                                         (6.1)

If `A(E)` buys all four actual triple-heads of `U`, the partial word

`D:d, A:E, C:U, B:{h}`                                        (6.2)

four-funds and is literal EFX unless `B` vetoes an actual `U` head.
Row `D` buys `U` whole from (6.1), row `A` buys its heads by hypothesis,
and all other new ordinary heads are singletons. If `B` vetoes a
physical triple-head `J subset U`, instead use

`D:d, A:E, B:J, C:{h}`.                                       (6.3)

The new `B` receipt funds. Both active rows buy every pair-head of `J`:
each is a subset of the very triple `J` whose whole value is bounded
by their established `U`-head budgets. Both inactive funded rows buy
every pair-head; all remaining heads are singleton or empty. Hence
(6.3) is four-funded literal EFX as well.

Thus every surviving actual `D`-paid `H`–`Q` cross must satisfy

`max_{u in U} A(U minus {u})>A(E)`.                            (6.4)

This is now valid in **both** veto branches. It remains a necessary
strict head failure, not a proof that a cross with the reverse budget
exists. In the mixed branch `T` need not be `D`-independent, so a paid
triangle alone does not establish that an `H`–`Q` cross exists.

## 7. A further exact reduction when the new bank E is cofunded

This section assumes the explicit subcase `D(E)>=f_D`. It is a
consequence within the original leaf, not an added standing premise.

First,

`A(H)<f_A` and `A(Q)<f_A`.                                    (7.1)

Indeed, `D:E,A:H,C:Q,B:h` would be a four-funded literal EFX partial
if `A(H)>=max(f_A,m_A(Q))`. The designated paid pair buys the `H,Q`
heads from (4.1), `A` buys `Q` heads by this comparison, and the two
inactive rows buy every pair-head. So

`A(H)<max(f_A,m_A(Q))`.

Combine this with (5.1). If `A(Q)>=f_A`, then (5.1) forces
`m_A(H)>A(Q)`, hence `A(H)>A(Q)>=f_A`; the other inequality would
force `m_A(Q)>A(H)`, hence `A(Q)>A(H)`, a contradiction. Thus
`A(Q)<f_A`, and the other inequality then gives `A(H)<f_A`.

Every pair in `H` or `Q` is now globally cold. Put `u=T minus E`, a
single physical good. Every pair `{u,x}` with `x in H union Q` is
globally cold too: if one active row paid it, give `E` to the other
active row and retain the actual `C`-funded trio on the other side.
All three ordinary receipts fund and all trio heads are globally cold;
bare inactive `B` buys all their pair-heads. This is directly a
four-funded literal EFX partial. Inactive rows pay no pairs by definition.

Consequently, for **every** triple `J` in either four-set `H+u` or
`Q+u`,

`D(J)<=eta`, `A(J)<f_A`, and `B(J)<f_B`.                        (7.2)

To see this, retain `C`'s funded trio on the opposite side.

* If `D(J)>eta`, use `D:J,A:E,C:opposite,B:h`. Every `J` head is a
  globally cold pair, and `D` buys the opposite trio whole from (4.1).
  This is an eligible improvement or four funding.
* If `A(J)>=f_A`, use `D:E,A:J,C:opposite,B:h`. Every trio head is
  globally cold, so this is four-funded literal EFX.
* If `B(J)>=f_B`, use `D:h,A:E,C:opposite,B:J`. Again every trio
  head is globally cold, so all four funded receipts buy them.

Each displayed word has disjoint physical rooms. This cofunded-bank
reduction does **not** identify `u` with the original spare `z`.
In particular no comparison such as `C(u)<C(z)` has been proved here.
That comparison belongs to a different original width-(3,2,3) source
argument and must not be transported merely because the new diagrams
have two trios and a paid bank.

## 8. A conditional mixed-branch exit with a cold new bank

Suppose `D` was nominated to be a triangle-paying row, `D(E)<f_D`,
and an actual `q in Q` satisfies

`A(z+q)>A(P)`.                                                 (8.1)

Then the source exits. This argument also applies when `H=P`; it
does not assume that `z` lies outside `H`.

First put `u=T minus E`. Every `D` pair `{u,x}` with `x in H union Q`
is cold. If it were paid, give it to `D`, retain `E` at `A`, and
retain the actual `C`-funded trio on the other side. Both active rows
buy that trio whole from (4.1), (3.1), and (5.1); the two inactive
funded rows buy all pair-heads. This is four-funded literal EFX.

Both `H` and `Q` are `D`-independent by (4.1). A `D`-paid triangle
therefore has exactly one vertex in each of `T,H,Q`: two vertices in
`T` would either be the cold pair `E`, or include `u` and require
one of the just-excluded `u` cross edges. A triangle wholly in `T`
also contains `E`. Take a triangle and replace its `T` vertex by a
`D`-dearest good `s` in `T`, and its `Q` vertex by a `D`-dearest good
`r` in `Q`. Additivity preserves all three paid edges. Moreover `s`
belongs to `E`: otherwise `s=u` would pay the cross edges that were
just excluded. Thus for some `x in H`, the pairs `sx,sr,xr` are paid.

Equation (2.1) and (8.1) give

`A(q)>A(P)-A(z)>=m_A(H)`.

The last comparison holds for `H=P` because every omitted `P` atom
is at least `z`; for `H=P-p+z`, the largest `H` pair is `P-p`,
since `z` is no dearer than either of its other two goods. Since
`A(q)<f_A`, equation (5.1) now implies `A(Q)<f_A`.

No `D`-paid pair can join `q` to `H`. Otherwise, for such a pair
`{x',q}`, the quartet in Section 6 satisfies

`A(U)=A(H-x')+A(Q-q)<A(q)+A(Q-q)=A(Q)<f_A`.

It is bought even whole by the funded actual bank `E`, so Section 6
exits. Consequently the lifted triangle has `r!=q`.

Let `y=E minus {s}`. Each endpoint of `E` has `A` value at least
`A(z)`. If `e=R`, this follows from maximality of `e` among the three
pairs in `S`; if `z in e`, write `e={r_0,z}`. Then
`A(r_0)+A(z)>A(P)>=3A(z)`. When `H=P`, the bank remains `E=e`,
whose other endpoint is `z` itself. In the mixed branch that endpoint
is replaced by the actual `p`, with `A(p)>=A(z)`. Thus the assertion
holds for the actual `E` in either construction.

Use the physical partial word

`D:{s,r}, A:{y} union (Q minus {r}), C:H, B:{h}`.                (8.2)

The new active pair and triple are disjoint from each other and from
`H`; exactly the good `u` remains free. Row `D` funds its paid pair
`sr` and buys `H` whole by (4.1). The three heads of the `A` trio
are `Q-r`, which costs at most `D(Q)<=eta<f_D`, and the two pairs
`y+q'`, which cost at most `D(s)+D(r)` because `s` and `r` are
dearest in their respective physical sets. Row `A`'s new receipt
contains `y+q`, worth at least `z+q>A(P)`, so it funds and buys all
`H` heads by (2.2); it buys the new `D` singleton heads from funding.
Both inactive funded rows buy all pair-heads, and bare `h` has only
its empty head. Thus (8.2) is a forbidden four-funded literal EFX
partial.

This proves the conditional exit with no count, cover, or no-K4
assumption beyond the explicitly supplied paid triangle at `D`.

## 9. Exact remaining question

The former missing mixed-branch bound `D(Q)<=eta` is resolved at the
licensed secondary choice, and the actual disjoint bank for the mixed
branch is explicitly `E`. What remains is an exit for **every** original
price profile with these data and the worksheet's twelve union edges and
minimum cover three. Equation (6.4) may fail to supply a usable quartet;
if `D(E)` is paid, (7.1)–(7.2) give a stronger two-trio/four-set structure
but do not by themselves establish a complete recut. If it is cold,
that cofunded reduction is unavailable. For a triangle-paying nominee,
Section 8 now excludes the cold-bank regime whenever (8.1) holds.
Consequently its precise remaining price condition is
`A(z+q)<=A(P)` for every `q in Q`. The cofunded new-bank regime is
separate. Neither remaining regime is claimed closed in this note.

The inherited proofs used are precisely `WIDTH-233.md`, Sections
2–5b, with the original eligible maximum and no-complete/no-four-funded
hypotheses. No individual-K4 theorem, finite support census, changed
marker, numerical search, or jointly chosen independent source is a
premise of the deductions above. No Lean was written or run.
