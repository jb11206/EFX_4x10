# Worksheet 95 — actual-source audit and two-active width lemma

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

Status: rigorous partial progress; this note does **not** close the twelve-edge, triangle, minimum-cover-three leaf.

**Independent review update:** the separate width `(2,2,4)` exit has been checked in full below. Consequently only width `(2,3,3)` and `(3,2,3)` need remain after that exit is incorporated.

## Exact source being used

The specified case has four labelled agents, nine ordinary physical goods `I`, and a true common favourite `h`. At the selected simultaneous marker vector write `f_i = v_i(h)`. Ordinary valuations are positive and subset generic, and `f_i` strictly exceeds every ordinary singleton. There is no complete literal EFX allocation and no four-funded literal EFX partial allocation. Funding always means value at least the recipient's own actual `f_i`.

For each designated row `D`, the standing inlet supplies an attained maximum `eta_D`, with

`max_{x in I} v_D(x) < eta_D < f_D`,

over actual literal EFX partial allocations with `D` deficient and the other three agents funded. An attained representative has precisely one free ordinary good `z`, a bare favourite at another label `B`, and disjoint ordinary rooms

`D:R, A:P, C:Q, B:{h}`.

Here `R,P,Q,{z}` partition `I`; `v_D(R)=eta_D`; and `P,Q` fund their actual recipients. All original literal deletion inequalities hold at the unchanged prices. The maximum is over eligible partial allocations, not merely over the representatives with exactly one free good.

### Standing inputs and their limits

- [Attainment at the same marker](../../frontier-package/designated-eta-complete/README.md) and [Worksheet 3](../replay-w3-complete/W3.tar.xz), in particular the omission thresholds and the attained maximum, supply the eligible maximum, strict singleton floor, bare marker and one-free representative.
- Attainment at the upper marker supplies neither the padded-room payment sign nor a generic intermediate-price dichotomy. In particular the upper `Gamma^-` and lower `eta^+` normalisations are not interchangeable.
- The two-continuer budget is proved below at the actual prices. No independent proof of the standing normalisation is intended here.

## Guard observation

The absence of a four-funded partial implies absence of three disjoint, internally literal-EFX funded ordinary receipts at distinct agents. For completeness, put bare `h` at the omitted agent. If its owner objects, choose a most valuable literal deletion head of an ordinary room and give it to the current bare owner, moving `h` to the former owner of that room. The incoming ordinary owner strictly improves on its marker and therefore is funded. It buys all other ordinary literal heads by maximal choice of the head; the two continuing ordinary owners buy all heads of the new room because it is a subset of a previously affordable head. Each exchange removes at least one allocated ordinary good. Hence the process terminates at a literal EFX four-funded partial, a contradiction. This uses actual physical deletion and unchanged prices throughout.

## Same-price two-continuer budget, with proof

Let `T` be any ordinary packet disjoint from `P` and `Q`. Suppose `P` and `Q`, at their own actual rows, buy every literal head of `T`.

First, `v_B(T) < f_B`. Otherwise `B:T, A:P, C:Q` is a three-funded internally literal-EFX stock. Row `B` already bought the old heads of `P,Q` from `f_B`, and its new receipt is at least `f_B`. Rows `A,C` buy all heads of `T` by hypothesis and retain their old mutual EFX inequalities. The guard observation excludes this stock.

Second, `v_D(T) <= eta_D`. If `T` were strictly better at `D`, it would buy all old heads of `P,Q` because `R` did. The continuing rows buy all heads of `T` by hypothesis. Row `B` buys `T` even whole, by the first part, and retains its old comparisons to `P,Q`. Thus `D:T, A:P, C:Q, B:{h}` is actual literal EFX. If `T` funds `D`, it is forbidden four-funded stock. Otherwise it is an eligible partial strictly improving on the attained maximum. Both alternatives contradict the inlet.

Consequently appending the real spare `z` to `R` must violate a literal-head comparison at at least one of the two actual continuing rows. Positivity gives `v_D(R+z)>eta_D`; the budget excludes the possibility that both continuers pay all new heads. This conclusion does not require the padded deficient room to fund `D`.

## Active designated row: the bare owner is inactive

Assume precisely two rows pay any ordinary pair; call them `D` and `A`. Appoint `D` as the designated row. Both inactive rows pay no ordinary pair; because their funded ordinary receipts must reach their marker and ordinary singletons are below it, each inactive funded ordinary receipt contains at least three goods. The deficient room contains at least two goods because its value exceeds every ordinary singleton.

If bare `h` were held by the other active row `A`, the two actual continuing rows would both be inactive. Exactly eight ordinary goods are allocated in the one-free representative. The lower bounds on their room widths force the widths to be `2,3,3`, with `|R|=2`. Every literal head of `R+z` is then a physical ordinary pair. Each inactive continuer values it strictly below its marker, hence strictly below or at its own funded receipt. Both continuers therefore buy all new heads, contradicting the two-continuer budget.

Thus `h` is held by an inactive row `B`. The other active row `A` is an actual ordinary continuer, together with the remaining inactive row `C`.

The three exact possibilities are

| Deficient `R` | Active funded `P` | Inactive funded `Q` |
|---:|---:|---:|
| 2 | 2 | 4 |
| 2 | 3 | 3 |
| 3 | 2 | 3 |

Indeed the lower bounds are `2,2,3`, and the three widths sum to eight.

In the first two rows of the table, every head of `R+z` is a pair. The inactive continuer `C` buys each such head, so the other active row `A` must strictly veto at least one pair `e` contained in `R+z`. Therefore

`v_A(e) > v_A(P) >= f_A`,

and `e` is paid by the **actual continuing** active row. It is disjoint from `P` and `Q`. In the width `(2,2,4)` case, `A` pays two disjoint physical pairs, namely its old room `P` and `e`.

### Additional exact signs

Write `S=R union {z}`. No pair inside `S` is paid by `D`: every such pair has only singleton literal heads, which both funded continuers can afford, so the two-continuer maximum bounds its value by `eta_D<f_D`. No pair inside `S` is paid by the original bare owner either. Indeed a paid pair `e` there would permit `D:{h}, B:e, A:P, C:Q`; both changed recipients retain every old `P,Q` head comparison because their receipts reach their actual marker, and all new heads are singletons or empty. That would be a literal four-funded partial. For an active-nominee source with exactly two active rows, every globally paid edge in `S` thus has the other active row `A` as its only payer.

When `|R|=2`, the same budget applies to all three pairs in `S`, so `R` is a maximum-valued pair there at `D`. Positivity and singleton genericity imply that the actual spare `z` is strictly cheaper at `D` than either good of `R`.

## Independently checked strengthening of an exclusive-triangle exit

The *personal intersecting book* hypothesis is unnecessary in the
[exclusive-triangle lemma](EXCLUSIVE-TRIANGLE.md). Here is the recut:

Suppose designated `D` pays all three edges of a physical triangle `H`, and every paid edge of every other row is disjoint from `H`. Then `S,P,Q` each contain exactly one vertex of `H` and each have size three. For `S`, two triangle vertices would be a paid `D`-pair in `S`, forbidden above. For a keeper room of size at least three, two triangle vertices would yield a literal old head containing a `D`-paid pair, contradicting its affordability from `eta_D<f_D`. A keeper pair contains no `H` vertex because it is paid by a different row. Since all three `H` vertices are somewhere in `S,P,Q`, each of those sets must contain one, and neither keeper is a pair. Nine goods then force three trios.

Appending `z` to `R` gives a trio `S`; by the two-continuer budget, an actual continuing row, say `A`, strictly vetoes a physical pair `e` in `S`. Thus `v_A(e)>v_A(P)>=f_A`. The outside-authorship assumption gives `e intersect H = empty`. Let `t` be the unique vertex of `H` in `Q`. Use the physical allocation

`D:H minus {t}, A:e, C:Q, B:{h}`.

The pairs are disjoint from each other and from `Q`. At `D`, the new pair is funded and therefore exceeds `eta_D`, so it preserves every old `Q`-head comparison. At `A`, its veto pair strictly exceeds its **actual old receipt** `P`, so it likewise preserves every old `Q`-head comparison. At `B`, `h` already bought those `Q` heads. Every remaining new rival head is an ordinary singleton or empty, bought from each funded receipt. This is a literal four-funded partial, a contradiction.

In particular no claim that every pair disjoint from `e` is cold at `A` is required. The actual strict receipt comparison carries the head inequalities. This improves a scoped exit but does not imply that all Worksheet 95 triangle books have the needed outside-authorship restriction.

## What this does not yet prove

None of the last deductions used the twelve-edge count or the minimum-cover-three geometry. They give a stricter actual-source entrance for the specified case, but still leave all three displayed width signatures. In particular, when `|R|=3`, the heads after appending `z` are triples, and an inactive continuer can veto one. An unpaid-pair hypothesis does not bound the value of an arbitrary triple.

Remaining requirement at this stage: exploit the twelve-edge union of the two active threshold graphs and a physical three-cover on one of these three real source signatures. A proof must retain the actual labels `A,B,C` of the chosen source, or explicitly justify a new appointed source; it cannot silently reuse the same continuing owner after switching the designated row.

## Further progress: width `(3,2,3)` and a co-funded old bank

The rest of this note uses `D:R`, `A:P`, `C:Q`, `B:{h}`, with `|R|=|Q|=3`, `|P|=2`, spare `z`, and `S=R+z`. Agents `D,A` are the two active rows; `B,C` are pairless. Assume additionally that **D pays the actual old bank P**. The source already says that A pays P. This is an additional, explicitly scoped condition.

### Bank escrow: Q is whole-cold at outsiders

At the unchanged prices,

`v_D(Q) <= eta_D`, `v_A(Q) < f_A`, and `v_B(Q) < f_B`.

The following actual-price minimal-demand escrow argument uses a co-funded exact bank but does **not** use a clique.

To test `v_A(Q)>=f_A`, set budgets `b_D=eta_D`, `b_A=min(v_A(P),v_A(Q))`, `b_C=v_C(Q)`, and `b_B=f_B`. To test either `v_D(Q)>eta_D` or `v_B(Q)>=f_B`, use the same budgets except `b_A=v_A(P)`. Appending `z` to `R` does not complete EFX, so a proper subset of `S` is strictly preferred to at least one budget. Choose such a physical `H` of minimum cardinality. Then all actual deletion heads of `H` are bought from all four budgets. Ordinary singleton prices are below the budgets, so `2<=|H|<=3`.

- If D demands H, give D:H and retain A:P,C:Q,B:h. This is an eligible strict improvement or four funding.
- If B demands H, A:P,C:Q,B:H are three internally EFX funded ordinary receipts. B improves on its old h receipt, so keeps its old P,Q comparisons; all H heads are paid by the old budgets.
- If A demands H, give D:P,A:H,C:Q,B:h. D's new paid pair exceeds eta and pays Q heads and H heads. A funds H. A pays Q heads either because H exceeds its old P or because H exceeds Q whole; the minimum escrow gives precisely these two alternatives. All other heads are old-paid or atomic.
- The remaining demander is C, and C:H strictly improves on Q. Give Q to the outsider whose assumed comparison is being tested. If that outsider is D, keep A:P,B:h: D strictly improves on eta and buys H heads from eta. If it is A, give D:P,A:Q,C:H,B:h: A buys H heads from its escrow budget, D buys them from eta, and C's improvement buys Q heads. If it is B, use the three internally EFX funded ordinary rooms A:P,B:Q,C:H. Their H heads are paid from the corresponding old budgets, and C buys Q heads because it improves on Q whole.

Every case contradicts the standing inlet. This proves the displayed claims, including D's stronger eta bound.

### Both physical sides are globally pairquiet

All pairs in Q are cold at D,A,B by the whole-Q bounds, and cold at C because C is pairless. All pairs in S are already cold at D,B,C. If A paid a pair e inside S, the allocation D:P,A:e,C:Q,B:h would be four-funded EFX: A's e buys Q even whole by `v_A(Q)<f_A`; D's paid P preserves its old Q-head bounds; all new heads are atomic. Thus S is globally pairquiet too.

For every physical triple T inside S,

`v_D(T)<=eta_D`, `v_A(T)<f_A`, and `v_B(T)<f_B`.

For D, apply maximality to T, whose pair heads are globally cold. For A, a funded T would give the same bank swap D:P,A:T,C:Q,B:h: A buys Q whole, and all T heads are globally cold pairs. For B, a funded T together with A:P,C:Q would be internally EFX three-stock. In particular D's R is its dearest triple in S; the actual spare z is D's cheapest good in S.

The actual append failure now has to be a strict veto by C. There is a physical triple T inside S with `v_C(T)>v_C(Q)>=f_C`.

### The veto triple contains the actual spare

In fact C does not fund R. Suppose C did. Append z to C's Q instead. If any outside row objects to a literal head of Q+z, choose a minimum-cardinality subset H of that head demanded by D at eta, A at its old P, or B at h. We do not use a budget for C. Since the initial head has size three, H has size at most three. Every H head is therefore a pair or smaller, and C:R, being funded at a pairless row, pays all of them automatically.

If D demands H, use D:H,C:R,A:P,B:h. D improves on eta and buys the old R heads since R's whole D-value is eta; the other head checks follow from the minimal budgets and C's pairless funding. If A demands H, use D:P,A:H,C:R,B:h; all old R heads are globally cold, and D buys H heads from its improved receipt above eta. If B demands H, A:P,B:H,C:R are internally EFX three-stock: R heads are globally cold, and A buys H heads from its old budget. All possibilities contradict the inlet. Thus no outside row could object, and appending z to Q would complete, also a contradiction.

Consequently the actual C-veto has the form

`T={z} union M`, where `M` is a two-element subset of R,

and the sole remaining good `u` of R satisfies `v_D(u)>v_D(z)` by the spare rank. We have `v_C(T)>v_C(Q)` while `v_C(R)<f_C`.

### D buys every literal head of Q+z, even whole

The old head Q costs at most eta by bank escrow. Suppose instead some head `{z} union N`, with N a physical pair in Q, costs more than eta at D. Let `u=R minus M` as above. Then `Y={u} union N` strictly exceeds eta at D because u is dearer than z.

Try D:Y,A:P,C:T,B:h. D buys the unchanged bank's singleton heads and pays T even whole, since every S triple costs at most eta. C is funded and pairless, and B is pairless on h, so both buy all new pair heads. A already buys all T heads because S is globally pairquiet. If A failed to buy a head of Y, it would have to be a mixed pair F={u,q} with q in N and `v_A(F)>v_A(P)`: pairs inside Q are cold. But then D:P,A:F,C:T,B:h is four-funded EFX, since T's heads are globally cold and all other rival heads atomic. Thus A cannot fail. The trial map is an eligible strict D improvement or four funding, a contradiction.

Hence D pays **each actual triple head of Q+z** from eta. No intermediate-price assumption enters.

### Retained-trio matching exclusions

Each of the actual C-funded trios Q and T has globally pairquiet heads. Therefore its physical complement cannot contain two disjoint paid pairs with distinct actual sponsors D,A: together with that C trio they would be internally EFX three-stock. In particular:

- In `I minus Q = P union S`, no such two-author pair matching exists.
- In `I minus T = P union Q union {u}`, no such matching exists.
- Since P is paid by both active rows, **every pair {u,q}, q in Q, is globally cold**. Any payer of such a pair could be paired with the other active owner of P while retaining C:T.
- The spare rank makes every `{z,q}`, q in Q, cold at D as well (also a consequence of the stronger whole-head budget above).

These are restrictions at the real source and actual free good, not merely at a graph-isomorphic layout.

### Remaining obstacle in a direct flexible-bank loop

One cannot yet infer that `v_C(z)<=v_C(q)` for every q in Q by a spare-for-held-good improvement: A's old bank may fail to buy a new mixed pair `{z,q'}`. Likewise mixed pairs between M and Q may be paid even though S and Q separately are globally pairquiet. A proof importing the globally pairquiet seven-good-reserve lemma must justify these mixed head comparisons or handle their failures explicitly.

The current exact next step in this co-funded subcase is a structural/count argument using the two retained-trio matching exclusions, both actual threshold graphs, the designated spare rank, exactly twelve union edges and minimum cover three. The notes do not claim those conditions are already contradictory.

### A checked quartet transfer: a D-diamond completed by the other payer

Retain all the co-funded-bank conclusions above. Thus Q and T are disjoint actual C-funded trios, `v_C(T)>v_C(Q)`, both are whole-cold at A, and both cost at most eta at D. Let `c in T` and `q in Q`. Suppose A pays the physical cross pair `e={c,q}`. Write the old bank as `P={p,b}`, ordered so that `v_D(p)>=v_D(b)`. Assume

1. p is at least as expensive at D as every other ordinary good; and
2. D pays both `{b,c}` and `{b,q}`.

Then this source exits. Put

`U = (T minus {c}) union (Q minus {q})`, a physical quartet.

At C, the removed physical pair e is below its marker because C is pairless, whereas Q and T each fund C and T is strictly dearer than Q. Consequently

`v_C(U)=v_C(T)+v_C(Q)-v_C(e)>f_C`.

At A, both old trios are whole-cold but e funds, so

`v_A(U)=v_A(T)+v_A(Q)-v_A(e)<f_A<=v_A(e)`.

Thus A:e buys U even whole. Every actual deletion head of U consists of all two goods from one old trio after removal of c or q, together with one good from the other side. For example its D-value has the form `v_D(Q)-v_D(q)+v_D(t)` with `t in T minus {c}`. Funding of b+q gives `v_D(q)>=f_D-v_D(b)`, while `v_D(t)<=v_D(p)` and `v_D(Q)<=eta_D<f_D`. Hence

`v_D(Q)-v_D(q)+v_D(t) < v_D(b)+v_D(p)=v_D(P)`.

The same calculation using T and c treats the other actual heads. So D:P buys every literal U head.

Use D:P,A:e,C:U,B:h. All receipts are funded, and every new comparison has been checked except possibly B's view of U. If B buys all U heads, this is a four-funded literal EFX partial. If it rejects a physical head H of U, then D:P,A:e,B:H are internally literal-EFX three-stock: H funds B, and D and A buy H even whole by the inequalities just proved. The guard observation again exits. No comparison involving an invented marker is used.

#### Graph-only sufficient condition under no personal K4

If the independently supplied no-personal-K4 theorem is available at this actual source, hypothesis 1 need not be checked separately when **both** endpoints of P pay with both c and q at D. Those five D-paid pairs form the diamond with central edge P and missing edge cq. Indeed let `p>=b`. If `c>=b` or `q>=b`, the other paid b-spoke implies D also pays cq, making a personal K4. Thus both c and q are strictly below b. Any other ordinary r above b would form a personal K4 with p,b,c: all edges follow from p+b, b+c, and monotonicity. Therefore P consists of D's two dearest ordinary goods. The quartet proof applies.

This rules out the source pattern “a D-paid diamond on P,c,q, with its missing cross edge paid by A,” when c and q lie in the two actual C-funded trios T and Q. It specifically removes the twelve-edge abstract support found during the structural probe, whose union is the three-core triangle joined to three exterior vertices. It is a hand exit for a scoped source pattern, not yet a classification of all twelve-edge supports.

The same quartet proof is **symmetric in the two active rows** once these source bounds have been established: both Q and T are whole-underfunded at both active rows. If one row pays cq and the other pays the diamond centered on P, the first buys U whole; the diamond payer buys every U head by the same calculation using its strict whole-Q and whole-T marker bounds. Thus either coloring of a cross edge completing the other active row's bank-centered diamond is excluded. No assumption about the other row's independently appointed maximum is needed.

#### The stronger actual-price quartet test

The diamond is only a sufficient way to verify one budget. The full checked criterion is simpler: for **any** cross pair e={c,q}, c in T and q in Q, paid by one active row X, put U=(T-c) union (Q-q). If the other active row Y buys every literal U head from its old co-funded bank P, the same stock argument exits. C's U funds by pairlessness; X buys U whole from its paid e because both Q,T are whole-cold at X. If B vetoes an actual U head, X:e,Y:P,B:head are three-stock; otherwise X:e,Y:P,C:U,B:h is four-funded.

Thus a surviving actual source must satisfy, **for every active-paid cross pair e**, a strict opposite-row head failure `max_{u in U} v_Y(U-u) > v_Y(P)`. This is a four-way strict linear disjunction, not merely an uncoloured support test. In particular no such cross pair can be paid by both active rows: at the second payer too, U whole would be below its marker and below its bank P.

This stronger test removes a later price-feasible structural diagnostic missed by the diamond screen: with P=01, T=234, Q=678, and D prices `(13,4,11,1,2,2,7,6,1)`, bank value 17, the other row pays e=28. Its complementary U=3467 has maximum D-head 15. The quartet construction therefore exits. This numerical example was only a diagnostic of local source guards, never a genuine no-EFX counterexample.

#### Five-good active recut around the same quartet

The rigid allocation of P and e to the active rows is not necessary. Let u be the single ordinary good outside P,Q,T, and let `K=P union e union {u}`, a physical five-set. The four-set U still funds C. Suppose K has a physical partition into a pair V and a triple W that can be assigned to the two active labels so that both receipts fund, both buy every literal U head, and the two assigned receipts are mutually literal EFX. Then use those active rooms, C:U,B:h. The inactive C buys every active-room head, because each is a pair or smaller.

If B also buys every U head, this is complete literal EFX (2+3+4+1 goods). If B rejects a physical U head H, explicitly give B:H and C:{h}, retaining both active rooms. Every room now has size at most three. Both inactive funded rows buy all pair heads; the active rows buy H even whole from their U-head budgets and keep their mutual comparisons. Thus this is a four-funded partial. No separate guard-lift result is required for this specialized branch.

The existence of a suitable pair/triple partition of K remains a condition, not an established universal theorem. As a diagnostic, it removes the adjusted local-guard survivor with D prices `(16,7,14,1,5,2,10,9,1)`, other active A prices `(22,8,10,7,10,7,1,5,19)`, markers 22 and 28, P=01,T=234,Q=678,u=5. Choose A-paid e=28 and U=3467. The rigid D-bank P has value 23, below U's maximum D-head 24, but the five-good recut D:02,A:185 gives receipts 30 and 34, which buy U's head maxima 24 and 22 and are mutually EFX. Again this illustrates a sound exit; it does not certify all price profiles of the support.

### Secondary saturation and a precise residual in the direct loop

The following extra statements require choosing, **before source-width dispatch**, a one-free eta source maximizing the sum of the other three agents' actual receipts among all such sources with D's unique physical R fixed. This finite choice is licensed, but one must not maximize only within a narrower co-funded-bank family and then use an improvement leaving that family. Name the actual roles P,Q,B after making the choice.

At such a source `v_A(z)<=v_A(p)` for both p in P. Otherwise replacing that bank good by the actual spare strictly improves A, keeps funding, and exposes only atomic new heads. D still buys those heads from its strict singleton floor, and both inactive agents buy them from funded receipts. This is a valid one-free eta source with D:R fixed and a strictly larger peer sum. In particular, if an actual pair `{z,q}`, q in Q, costs more than A's old P, then q is dearer at A than either bank good.

If A's old P buys **all** mixed pairs `{z,q}`, q in Q, every proposed C-swap `Q-y+z` is affordable to the other rows: D buys it even whole by the earlier eta budget, A buys its pair heads by this extra guard, and B is pairless. Thus secondary maximality implies `v_C(z)<=v_C(y)` for every y in Q.

Appending z to Q must still fail. D buys every new head from eta, and Q itself is whole-cold at A,B. Hence an actual outside veto has the form `X={z} union N`, N a pair in Q, at A from P or at B from h. Let y be the remaining Q good. Then `U'={y} union M` funds C and strictly improves its old Q, by the secondary C rank and `v_C(z+M)>v_C(Q)`.

- If the vetoer is B, this exits. B buys U' heads because its strict veto of X and the whole-cold Q imply `v_B(z)>v_B(y)`, and the pairs in z+M are globally cold. If A buys all U' heads, A:P,B:X,C:U' is internally EFX three-stock. Otherwise A strictly vetoes a mixed pair F={y,m}, m in M, from its old P. Then D:P,A:F,B:X is three-stock: D pays X even whole from eta; A's improved pair keeps all X-head comparisons, which its old P bought by the assumed spare-pair guard; B buys the two new atomic-headed banks from its funding.
- If the vetoer is A and D:P buys every U' head, D:P,A:X,C:U',B:h is four-funded EFX. A buys U' heads because its veto of X and the whole-cold Q imply `v_A(z)>v_A(y)` and all S pairs are cold. D buys X whole from eta. The inactive C and B buy all pair heads automatically.

Therefore a surviving co-funded width-(3,2,3) source at this secondary choice must satisfy at least one of these precise alternatives:

1. A strictly vetoes a mixed pair `{z,q}` from P, necessarily with `v_A(q)>max_{p in P}v_A(p)`; or
2. A buys every mixed pair z+q from P, but strictly vetoes a triple X=z+N from P, while D strictly vetoes a mixed pair `{y,m}` from its co-funded bank P, where y=Q minus N and m belongs to the fixed pair M from the actual C-veto T=z+M.

The second alternative is where importing the globally pairquiet seven-good-reserve proof would hide an unpaid literal-head guard. No closure of these alternatives is claimed here.

## Independent review of the complete width-(2,2,4) exit

Every physical head is checked below. The argument is count-free but is used here only within Worksheet 95.

Let the actual active-nominee source be D:R, A:P, C:Q, B:h with `R={a,b}`, `P={c,d}`, `|Q|=4`, and one spare z. Rows C and B are inactive. Write `eta=v_D(R)` and `S=R+z`. All S pairs have D-value at most eta; consequently z is D-cheapest in S. The actual append veto gives a physical pair `e subset S` with `v_A(e)>v_A(P)`.

First `v_D(P)<=eta`. If not, D:P,A:e,C:Q,B:h is literal EFX: both changed ordinary receipts strictly improve their actual old ones and therefore retain all Q-head comparisons; every other new rival head is an ordinary singleton. It would either be an eligible D improvement or four funding.

Try appending z to A's old pair P. This is a complete map. The only possible new failure is a D veto of a pair containing z: both inactive observers buy every pair head, and D buys P whole by the preceding bound. Rename c,d if necessary so that `v_D(c+z)>eta`. Then `v_D(c+d)<=eta` implies `v_D(d)<v_D(z)`.

Let t be the unique physical member of S outside e. Use the complete allocation

`D:{c,t}, A:e union {d}, C:Q, B:{h}`.

The rooms are physically disjoint and have sizes 2,3,4,1, so every good is allocated. D strictly improves, since `v_D(t)>=v_D(z)` and `v_D(c+z)>eta`. A strictly improves on its original P, since e already exceeded P and d is positive.

The two improvements retain every old Q-head comparison. At D, the three possible heads of A's new trio are e itself, already at most eta, and the pairs `{s,d}` for s in e. If s is a or b, the inequality `v_D(d)<v_D(z)<=v_D(the other R good)` gives `v_D(s+d)<eta`. If s=z, then `v_D(z+d)<2v_D(z)<=v_D(a)+v_D(b)=eta`. Thus D buys all of A's literal new heads. A buys the singleton heads of D's new pair from its funded, improved receipt. C and B buy all new pair heads because they are inactive, while B retains its unchanged old Q-head comparisons. The quartet Q has not moved or changed.

This is complete literal EFX, contradicting the inlet. The proof uses no padded-room funding, no price-gap dichotomy, no altered marker, no independent source identification, and no graph-count hypothesis.

## Independent review of the width-(2,3,3) note

The full standalone [width-(2,3,3) proof](WIDTH-233.md) was read and checked. Sections 2–6 are valid at the positive actual-source inlet. In particular, its pair bound on P+z is obtained from physically disjoint recuts on P+t, where t=S minus e, followed by `v_D(z)<=v_D(t)`; it never requires simultaneously assigning z to two rooms. The two-stage complete recut proving that D buys every triple head of P+z has all literal heads accounted for, and both proposed maps partition the physical goods. The final inactive-observer residual is stated honestly. The two further comparisons in the C:P branch and the actual-payer head comparison in Section 6.1 also preserve the real room identities and all old Q heads.

The source statement should explicitly retain strict positivity of ordinary prices: the proof uses `eta+v_D(d)>eta`. This is supplied by the standing inlet; it is not a new restriction on Worksheet 95.

The numerical failed-local-shortcut example is correct. D pays exactly q1x,q1y,q1p1. A pays eleven pairs: xy, six x/y-to-pj pairs, and four x/y-to-q1/q2 pairs. Two overlap, leaving twelve physical union edges. The two active stars/triangles require cover {x,y,q1}, and no two-cover exists because x,y have five common neighbours while their pair misses q1p1. On the six local goods only two 3+3 partitions meet both old floors; the displayed A-head failures exclude each. The displayed append-to-A allocation is indeed complete EFX, so the example correctly refutes only an unsupported local Pareto claim, not the genuine obstruction theorem.

### Independently checked later closure of the bare-inactive veto

The subsequent argument strengthens the residual: the bare inactive row B cannot fund **any** triple H in P+z. By the existing whole-P coldness at B, such a triple would have to be H=z+c+d. Let p be the remaining P good and T=R+p. H and Q have all their D pair heads bought from eta; T is disjoint from both.

If a pair F in T funds D, the ordinary rooms D:F,B:H,C:Q are funded and internally EFX. Put h at A. If that is not EFX, give A its most valuable **whole** room among F,H,Q and give h to that room's former owner. A's chosen whole room is above its marker and buys every rival head. If the newly bare owner is B or C, it buys every pair head by inactivity; if it is D, it buys the H,Q heads from the proved eta bounds. Other comparisons remain the original stock comparisons. Hence this gives four-funded EFX, impossible. All T pairs are therefore D-cold.

Set `M=max` of A's pair-head prices of H and Q. If `v_A(T)>=M`, the complete map D:h,A:T,B:H,C:Q is literal EFX: D's h buys T's now-cold heads and the old H,Q heads; A buys the latter by its displayed budget; inactive B,C buy every pair. If `v_A(T)<M` but `f_A>=M`, use the complete map D:T,A:h,B:H,C:Q. D improves on eta and buys H,Q heads; A's h buys them by M and all T heads from the smaller T whole value.

In the remaining case `M>f_A` and `M>v_A(T)`, take a physical head pair G of H or Q attaining M. Give G to A, T to D, h to G's former inactive owner, and retain the other inactive funded trio. A's receipt is **equal to M**, hence funded, and buys T heads and every head of the unchanged trio. D improves from eta by the positive p and buys every new atomic head and the unchanged trio's old heads. Both inactive rows buy every pair head. All rows other than D fund, so this is a forbidden eligible strict improvement or four funding. Physical disjointness is exact, with only the discarded third good of G's old trio free.

This excludes all B-funded H, not merely strict B-vetoes. It uses the designated maximum over all eligible partials, and the complete branches do not require A to be funded. Consequently the width-(2,3,3) residual is only a strict triple veto by the actual inactive continuer C.

