# Worksheet 95: checked transfers from a co-funded width-(3,2,3) source

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

**Status: partial proof, not whole-leaf closure.** This file establishes actual-price source restrictions and sufficient exits for one remaining source type in Worksheet 95. It does not prove that every twelve-edge, minimum-cover-three input satisfies one of the exits. All constructions below are written arguments; no Lean was written or run.

## 1. Exact assumptions and notation

There are four labelled agents D,A,C,B, nine distinct ordinary physical goods I, and a strict common favourite h. Prices are positive additive ordinary prices at the same selected marker vector `f_i=v_i(h)`; every ordinary singleton is strictly below its observer's marker. A physical pair is paid at row i exactly when its value is at least `f_i`. Exactly D,A are pair-active. Consequently C and B value every ordinary pair strictly below their markers.

The genuine attained source under examination is

`D:R | A:P | C:Q | B:{h}`, with one ordinary spare z,

where `|R|=3`, `|P|=2`, `|Q|=3`, and `R,P,Q,{z}` partition I. This is literal EFX; A:P and C:Q are genuinely funded. The designated value `eta=v_D(R)` exceeds every ordinary singleton at D and is strictly below `f_D`. It is the maximum D-value among all eligible actual partial EFX maps with D deficient and the other three agents funded. The maximum applies regardless of the number of unassigned goods. There is no complete literal EFX map and no four-funded literal EFX partial.

The extra assumption defining this subcase is

`v_D(P)>=f_D`: the actual old pair P is funded at both active rows.

Write `S=R union {z}`. For any nonempty packet U, `H_i(U)` denotes the maximum value of a literal head `U minus {u}`, u an actual member of U. All conclusions concern these unchanged physical goods and prices. No padded-room funding sign, no intermediate-price interval, no equality of separately appointed source owners, and no shifted marker is assumed.

The twelve-edge count and exact cover-three condition are not used in the transfer lemmas. They remain available for the unresolved final dispatch.

### Three funded ordinary rooms

Some arguments below first produce three disjoint, internally literal-EFX ordinary rooms, funded at three distinct actual rows. This is sufficient to contradict no-four-funded. Here is the elementary justification. Put h bare at the fourth row. If its holder objects to an ordinary head, give it a highest-valued actual head among the ordinary rooms and give h to that room's previous owner. The incoming ordinary recipient strictly improves on its marker and pays every other ordinary head by the maximal choice. The two continuing ordinary recipients buy all heads of the trimmed room, because they already bought that old head even whole. Each exchange discards an allocated ordinary good, so the process terminates. All four receipts remain funded throughout, and the terminal map is literal EFX. This uses only the actual prices and physical deletions.

The final quartet exits below also have direct four-funded constructions and need not use this observation.

## 2. Bank escrow: the other old trio is whole-cold at outsiders

**Lemma 1.**

`v_D(Q)<=eta`, `v_A(Q)<f_A`, and `v_B(Q)<f_B`.

**Proof.** First test the contrary assertion `v_A(Q)>=f_A`. Assign temporary numerical budgets

`b_D=eta`, `b_A=min(v_A(P),v_A(Q))`, `b_C=v_C(Q)`, `b_B=f_B`.

For either of the other two contrary assertions, `v_D(Q)>eta` or `v_B(Q)>=f_B`, use the same budgets except `b_A=v_A(P)`. These are cash bounds, not changed valuations of h. Each budget exceeds its row's ordinary singleton prices.

Appending z to R cannot complete EFX. An actual proper head of S is therefore strictly desired by an outside observer from its old receipt, hence from one of these budgets, which are no larger. Choose a physical subset H of S of smallest cardinality strictly exceeding some budget. It can be chosen proper in S, so `2<=|H|<=3`. Every literal head of H is affordable from every displayed budget.

Consider an actual row demanding H.

- If it is D, use D:H,A:P,C:Q,B:h. D strictly improves on eta; it preserves all its old outgoing comparisons, and every outside row buys H heads. This contradicts maximality or no-four-funded.
- If it is B, the ordinary rooms A:P,C:Q,B:H are internally EFX and funded. B strictly improves on its old h budget and keeps all its old P,Q comparisons. The two other rows buy H heads from their budgets. This is forbidden three-room stock.
- If it is A, use D:P,A:H,C:Q,B:h. D's co-funded pair exceeds eta, so it buys the old Q heads and all H heads. A funds H. A buys Q heads either because H exceeds its old P budget or because H exceeds Q whole; the minimum in its escrow budget gives precisely these two alternatives. Other new heads are atomic or bought by minimality. This is four-funded EFX.
- Otherwise the demander is C, so H strictly improves on its old Q. If testing D's contrary assertion, use D:Q,A:P,C:H,B:h: D improves on eta and pays all H heads from eta. If testing A's assertion, use D:P,A:Q,C:H,B:h: A buys all H heads from the escrow budget, D buys them from eta, and C's improvement buys Q heads. If testing B's assertion, A:P,B:Q,C:H are internally EFX funded ordinary rooms: B buys H heads from its original h budget, A from P, and C buys Q heads because it improves on Q whole. Each case contradicts the standing assumptions.

The three asserted inequalities follow. ∎

The preceding cash-escrow argument is self-contained. It uses neither a clique nor a price change.

## 3. Two globally pairquiet sides and the actual C-veto

**Lemma 2.** Every pair contained in S or Q is unpaid at every row. Every physical triple T contained in S satisfies

`v_D(T)<=eta`, `v_A(T)<f_A`, and `v_B(T)<f_B`.

**Proof.** Any pair contained in S costs at most eta at D: assigning a more expensive such pair to D would retain all three other funded receipts, expose only atomic new heads, and improve D, contrary to its eligible maximum. Rows C,B are pairless. If A paid a pair e inside S, use D:P,A:e,C:Q,B:h. By Lemma 1, A's funded e buys Q even whole. D's co-funded P preserves its old Q-head comparisons. Every other new rival head is atomic. This would be four-funded EFX. Thus S is globally pairquiet.

Q is globally pairquiet because Lemma 1 makes it whole-cold at D,A,B, and C is pairless.

For a triple T inside S, all its heads are globally cold pairs. If its D-value exceeded eta, replacing R by T would contradict maximality or no-four-funded. If it funded A, D:P,A:T,C:Q,B:h would be four-funded: A buys Q whole by Lemma 1; D buys Q's old heads and T's cold pair heads; the remaining comparisons are cold pairs or atoms. If it funded B, A:P,C:Q,B:T would be internally EFX funded ordinary stock. ∎

It follows that R is D's most valuable triple in S. In particular,

`v_D(z)<=v_D(r)` for every r in R.

At the positive subset-generic inlet these inequalities are strict, though weak inequalities suffice below. Appending z to R can fail only at C, since A and B buy every S triple from their markers, and D's own receipt improves. Therefore there is an actual triple T inside S with

`v_C(T)>v_C(Q)>=f_C`.

This is a strict demand by the actual inactive continuing owner, not an arbitrarily chosen signer.

## 4. The real veto uses the spare, and D buys all Q+z heads

**Lemma 3.** C does not fund R. Hence the actual veto above has the form

`T={z} union M`, with M a pair in R.

Let u be the remaining good of R. Then `v_D(u)>=v_D(z)`.

**Proof.** Suppose C funded R. Try appending z to C's Q. If this complete allocation fails, choose a minimum-cardinality subset H of a failed literal head of Q+z that is strictly desired at one of the three budgets `eta` at D, `v_A(P)` at A, or `f_B` at B. Do not put C's budget into this minimisation. We have `2<=|H|<=3`, and all H heads are paid by the three listed budgets. The funded pairless row C can pay all H heads from R as well.

If D demands H, use D:H,A:P,C:R,B:h. D improves on eta and buys R even whole from that improvement. If A demands H, use D:P,A:H,C:R,B:h. D buys H heads from its improvement above eta; A funds H and buys R's globally cold heads. If B demands H, A:P,B:H,C:R are internally EFX funded ordinary stock; R's heads are globally cold, while H heads are bought by the listed budgets and C's pairless funding. All cases are impossible. Thus appending z to Q would complete EFX, also impossible. So C cannot fund R. Its actual funded S-triple must therefore include z. The rank assertion is from Lemma 2. ∎

**Lemma 4.** Every literal head of Q+z, including Q itself, has D-value at most eta.

**Proof.** Lemma 1 treats Q. Suppose another head `z+N`, N a pair in Q, cost more than eta at D. With M,u as in Lemma 3, `Y=u+N` also exceeds eta because `v_D(u)>=v_D(z)`.

Try D:Y,A:P,C:T,B:h. D buys T even whole, because Lemma 2 bounds T by eta, and buys the old bank's atomic heads. C and B buy every new pair head because they are inactive and funded. A buys every T head because S is globally pairquiet. If A failed on a head of Y, it would have to be a mixed pair `F={u,q}`, q in N, costing more than its old P: the internal Q pair is cold. But D:P,A:F,C:T,B:h would then be four-funded EFX, since T's heads are globally cold and all other new rival heads atomic. Thus A cannot fail. The trial allocation is a valid strict D improvement with all other rows funded, contradicting maximality or no-four-funded. ∎

## 5. Physical matching restrictions from the two real trios

**Lemma 5.** Neither `I minus Q=P union S` nor `I minus T=P union Q union {u}` contains two physically disjoint paid pairs with distinct actual sponsors D,A.

**Proof.** Retain respectively C:Q or C:T, and give the two pairs to their actual distinct sponsors. The three ordinary receipts fund, and the retained trio has globally cold pair heads by Lemma 2. Put B on bare h. B is pairless, so it buys the trio's heads, while every other new head is atomic. This is directly four-funded EFX. ∎

Since the old pair P is paid by both active rows, every physical pair `{u,q}`, q in Q, must be globally cold. Combining this with `v_D(z)<=v_D(u)` also makes every `{z,q}` D-cold. Lemma 4 is stronger: its entire triple heads are bought from eta.

These are restrictions on the actual T and actual omitted u. They cannot be attached to an arbitrary isomorphic support layout without identifying those physical source sets.

## 6. Quartet transfer with exact head budgets

**Lemma 6 (actual-price quartet exit).** Let e={c,q} be a paid pair at either active row X, with c in T and q in Q. Let Y be the other active row. Define the physical quartet

`U=(T minus {c}) union (Q minus {q})`.

If Y's old co-funded bank P buys every literal U head, then this source exits.

**Proof.** C is pairless, so `v_C(e)<f_C`. Since Q funds C and T strictly improves on Q,

`v_C(U)=v_C(T)+v_C(Q)-v_C(e)>f_C`.

Both Q and T are whole-cold at either active row, by Lemmas 1–2. At the payer X of e,

`v_X(U)=v_X(T)+v_X(Q)-v_X(e)<f_X<=v_X(e)`.

Thus X:e buys U even whole. Give X:e,Y:P,C:U,B:h. The active rows buy every U head by the two verified budgets, their mutual pair heads are atomic, and C buys all atomic heads from its funded receipt. If B buys every U head, this is a four-funded literal EFX partial.

Otherwise B rejects an actual three-good head H of U. Use instead X:e,Y:P,B:H,C:h. Both active rows buy H even whole; each inactive row is now funded and buys every pair head. Thus this too is explicitly four-funded literal EFX. ∎

**Necessary residual.** For every paid cross pair e between T,Q, a surviving source must have a strict head failure at the other active row:

`max_{w in U} v_Y(U minus {w}) > v_Y(P)`.

This is a disjunction of four actual strict linear inequalities. It must not be replaced by a claim about the pair graph alone. In particular no such cross pair can be paid by both active rows: in that case U whole is below the marker in both rows, and the opposite bank certainly buys its heads.

### A graph sufficient condition: opposite payer completes a bank-centred diamond

Suppose Y prices P={p,b} with p at least b, and p is a dearest ordinary good at Y. If Y pays both b+c and b+q, then the budget required in Lemma 6 holds. Every actual U head has the form `(Q-q)+t`, with t in T-c, or `(T-c)+r`, with r in Q-q. For the first type,

`v_Y(Q)-v_Y(q)+v_Y(t) < f_Y-(f_Y-v_Y(b))+v_Y(p)=v_Y(P)`.

Here Q is whole-cold, b+q is paid, and t costs at most p. The other type uses whole-cold T and paid b+c identically. This proves the head budget without changing a price.

If an independently justified no-personal-K4 theorem is available at this same source, the largest-ordinary-good condition follows from the **diamond** consisting of the five Y-paid edges P, p+c, b+c, p+q, b+q. Indeed c or q at least as expensive as b would make cq paid and yield a personal K4. Hence both are strictly below b. Any ordinary r outside P with value at least b would then form a personal K4 with p,b,c (c and q are already below b, so r is distinct). Thus P contains Y's two dearest goods. Lemma 6 therefore excludes either coloring of a cross edge completing the other row's bank-centred diamond. The no-K4 result is used only for this optional graph sufficient condition, not for the general actual-price quartet test.

## 7. Expanding the complementary five goods

The original bank need not remain fixed in the final exit. Let u be the unique good of I outside P,Q,T. For a paid cross e={c,q}, put U as above and

`K=P union e union {u}`, a physical five-set.

**Lemma 7 (five-good conditional exit).** If K has a partition into a pair V and a triple W, assignable to the two active labels, such that both assigned receipts fund, both buy every actual U head, and they are mutually literal EFX, then the source exits.

**Proof.** C:U funds by the calculation in Lemma 6. Give the active rows V,W, give U to C, and h to B. The active pair/triple, quartet and singleton partition all ten physical goods. The inactive C buys every active-room head because all such heads are pairs or singletons. If B buys every U head, the allocation is complete literal EFX.

If B rejects a U head H, keep V,W at their active owners, give H to B, and h to C. Every room now has size at most three. Both inactive recipients buy all pair heads from their funded receipts; the active rows buy H even whole from their U-head budgets and keep their tested mutual comparisons. This is four-funded literal EFX. ∎

Existence of this five-good partition is a condition, not a proved universal fact. There are ten physical pair/triple partitions for each specified active pair owner, twenty choices across both orientations. A diagnostic enumeration of successful examples does not prove coverage of all admissible prices.

For example, a local-guard diagnostic used P=01,T=234,Q=678,u=5 and active prices

`D=(16,7,14,1,5,2,10,9,1), f_D=22`,

`A=(22,8,10,7,10,7,1,5,19), f_A=28`.

The A-paid e=28 leaves U=3467. D's old bank has value 23, below U's D-head maximum 24, so Lemma 6 with the rigid bank does not apply. But D:02,A:185 has values 30 and 34, buys U-head maxima 24 and 22, and is mutually EFX. Lemma 7 exits. This illustrates a conditional construction; it is not a true counterexample or a universal support certificate.

## 8. Secondary saturation and the remaining direct-loop alternatives

This section adds a finite secondary choice: before dispatching by source widths, choose an actual one-free eta source maximizing the sum of the other three agents' receipts among all such sources with D's physical R fixed. One must not maximize only within the co-funded-bank subfamily and then deny a move leaving that subfamily. Name P,Q,B after making this choice. Every move below retains the actual row labels.

**Lemma 8 (bank rank).** At that chosen source,

`v_A(z)<=v_A(p)` for each p in P.

Otherwise replacing that bank good by the actual spare strictly improves A and preserves funding. Every new head is atomic: D buys it from its strict singleton floor; the other funded rows buy it from their markers. D:R and the one-free condition are unchanged, and A's improvement keeps all old outgoing comparisons. This contradicts the secondary choice.

If A strictly vetoes a mixed pair z+q from its old bank P, this implies that q is A-dearer than both bank goods. This is an actual price implication, not a support-count conclusion.

Suppose now A buys every mixed pair z+q, q in Q, from P. By Lemma 4, D buys every candidate replacement `Q-y+z` even whole. A buys its pair heads by the new guard and the globally cold internal Q pairs; B is pairless. Thus if C valued z above y, that replacement would preserve one-free EFX and strictly improve the peer sum. Therefore

`v_C(z)<=v_C(y)` for every y in Q.

Appending z to Q cannot complete. D buys all its new heads by Lemma 4; Q itself is whole-cold at A and B. So a veto must be `X=z+N`, N a pair in Q, at A from P or at B from h. Write y=Q minus N and `U'=y+M`. The secondary C rank gives

`v_C(U')>=v_C(z+M)>v_C(Q)`,

so U' funds C.

If B is the vetoer, the source exits. B's strict veto and its whole-cold Q imply `v_B(z)>v_B(y)`. Hence B buys U' heads by replacing y with the dearer z in the globally cold S pairs. If A buys all U' heads, A:P,B:X,C:U' are internally EFX funded ordinary stock: A buys X heads from the assumed spare-pair guard, B buys U' heads as just shown, and C is pairless and funded. If A fails, it strictly vetoes a mixed pair F={y,m}, m in M, from P. Then D:P,A:F,B:X are internally EFX funded ordinary stock. D buys X even whole from eta; A's improved pair keeps the X-head bounds of its old P; B funds and buys atomic pair heads.

If A is the vetoer and D:P buys all U' heads, D:P,A:X,C:U',B:h is four-funded EFX. A's strict veto and its whole-cold Q imply `v_A(z)>v_A(y)`, so A buys U' heads by S's global pairquietness. D buys X whole from eta. The two inactive rows buy all pair heads from funding.

Thus a surviving secondary-maximal co-funded source must satisfy at least one of these exact alternatives:

1. A strictly vetoes some pair z+q from P, necessarily with q A-dearer than both bank goods; or
2. A buys every z+q from P, but strictly vetoes `X=z+(Q-y)` from P, while D strictly vetoes a mixed pair y+m, m in M, from its co-funded bank P.

The second alternative is the extra head comparison missing from a direct import of the globally pairquiet seven-good-reserve proof. Cross pairs between S and Q are not known globally cold. These alternatives remain unresolved here, subject also to every earlier source restriction and every quartet/five-good exit.

## 9. What remains for Worksheet 95

The elementary width-(2,2,4) source has a separate complete exit. Width-(2,3,3) has its separate inactive-continuing-owner residual. This file treats only the co-funded portion of width-(3,2,3); it does not remove the non-co-funded old-bank portion.

Even within this file's subcase, no proof has been given that the twelve-edge, exact-cover-three assumptions force one of Lemmas 6 or 7, or eliminate both alternatives in Section 8. Structural support and linear-price diagnostics have repeatedly admitted candidates that later elementary recuts remove. Such candidates are not genuine bad profiles, and their feasibility is not a proof that the source survives all eligible-maximality tests.

**Remaining requirement at this stage:** use the real T,Q,u,z source, the two actual threshold graphs, the two retained-trio matching exclusions, all whole-trio and eta-head budgets, and the secondary ranks in a count-sensitive argument. For each surviving price/source branch, either exhibit a literal allocation satisfying Lemma 6 or 7, supply another fully checked recut, or save the precise additional head inequalities still needed. Do not identify pair-support enumeration with whole-leaf closure.
