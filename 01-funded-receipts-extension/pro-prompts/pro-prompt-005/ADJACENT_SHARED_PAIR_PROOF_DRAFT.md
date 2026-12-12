# Worksheet 5: adjacent keys with at least three actual sponsors

**Status:** checked written subcase proof. This closes the indicated adjacent-edge subcase, not the remaining private/private adjacent subcase or the whole prompt. No Lean was written or run. All prices remain at the original selected marker throughout.

## Precise statement and licensed source

There are four labelled agents and ten physical goods, with positive additive valuations, a common strict favourite `h`, and distinct ordinary subset prices at each agent. Write `f_i=v_i(h)` and `m_i=max_{g≠h}v_i(g)`. A physical ordinary pair is paid at `i` when its value is at least `f_i`. Suppose the union of paid pairs consists exactly of

\[
P=\{p,x\},\qquad Q=\{p,y\},
\]

with three different physical labels `p,x,y`. Suppose no agent pays both pairs and at least three agents are pair-active. Then a genuine bad marked profile, having neither complete literal EFX nor a four-funded literal EFX partial, is impossible.

The only nontrivial supplied source is the actual same-marker designated-deficit theorem from Worksheet 3: for every nominated row `W`, there is an attained eligible maximum `η_W` with `m_W<η_W<f_W`, and a literal EFX one-free allocation

\[
W:U,\quad J:B,\quad K:T,\quad D:\{h\},\quad z\text{ free},
\]

where `J:B` and `K:T` genuinely fund their respective true markers. The notation `B` here denotes a bank packet, not a row. The eligible maximum permits comparison with any literal EFX partial that keeps the other three rows funded, regardless of the number of goods left free. Among the one-free witnesses with the physical `W:U`, the bank owner and bank packet, and the bare holder fixed, choose the other funded ordinary receipt to have greatest value. This is a secondary maximum over a finite nonempty family and does not change `η_W` or any marker.

No third-active theorem, near-η price gap, padded-room funding, joint selection of appointed sources, or distinct disjoint-pair sponsors is assumed.

## 1. A reserve with two sponsors forbids a pair of distinct funded triples

Since the support sets of `P` and `Q` are disjoint, at least one of them has at least two actual sponsors. Name this pair `Q`. Choose one real `P` sponsor and call it `W`. Thus `W` pays `P` and does not pay `Q`.

Every `Q` sponsor `i` has

\[
v_i(p)+v_i(y)\ge f_i>v_i(p)+v_i(x),
\qquad\text{hence }v_i(y)>v_i(x).
\]

**Reserve lemma.** There cannot be two disjoint physical triples `A_1,A_2` in the seven-good inventory `I\Q`, funding distinct actual rows `r_1,r_2`.

If a `Q` sponsor is different from both rows, give the two triples to their respective sponsors, `Q` to that additional sponsor, and bare `h` to the fourth row. Each triple omits `p`, so none of its pair heads is `P` or `Q`; every such head is below every marker. The pair's heads are singleton goods below every marker, and the head of bare `h` is empty. All four receipts are funded, so this is literal EFX.

Otherwise all `Q` sponsors belong to `{r_1,r_2}`. There are at least two, so both rows are `Q` sponsors. If neither triple contains `x`, retain them and give `P` to the real `P` sponsor `W`. If one triple contains `x`, replace that single physical `x` by `y` in that triple, and then give the freed pair `P` to `W`. At its actual owner the modified triple strictly increases, by `v_i(y)>v_i(x)`. Disjointness is preserved: both original triples avoided all of `Q`, and only one contained `x`. Both resulting triples omit `p`, so every pair head remains globally unpaid. Give bare `h` to the remaining row. Again all four receipts fund and every literal head is affordable. This proves the lemma.

The substitution uses the price comparison at the actual changed triple owner; it does not move a packet between unrelated sponsors.

## 2. The seven-good lemma with an explicit no-clash premise

The following version isolates what is used in the fixed-bank argument.

**Lemma.** Let `B` be a physical ordinary pair and `L=I\B`. Suppose every pair in `L` is below each row's marker. Suppose a genuine attained one-free source is

\[
W:U,\quad J:B,\quad K:T,\quad D:\{h\},\quad z\text{ free},
\]

with `U,T` disjoint triples partitioning `L\{z}`, `J` and `K` genuinely funded, and `v_W(U)=η_W>m_W`. Choose the source with the secondary maximum specified above. Suppose also that two disjoint `L` triples funded at two distinct rows different from `W` are impossible. Then the source yields a contradiction.

Call such a forbidden pair of triples a clash. Only the no-clash property is used below; `W` is not required to fund `B`.

### 2.1 The free good is weakly cheapest in `U` at `W`

For `u∈U`, replace `u` by `z` in `W`'s receipt, leaving all other rooms fixed and freeing `u`. If this increases `W`, its old outgoing comparisons remain true. The new receipt is a triple in `L`; all its pair heads are below the markers of the other three funded rows. Thus it is an eligible improvement, or a four-funded partial, both excluded. Therefore

\[
v_W(z)\le v_W(u)\quad\text{for every }u\in U.
\]

Consequently `η_W` buys every actual three-good head of `U+z`, including the head `U` formed by deleting `z`.

### 2.2 The only possible objection to appending at `W` comes from `K`

Append `z` to `W:U`. Only heads of this new quartet need new checks. If `J` or `D` objects, the objected-to triple is funded at that row and is disjoint from old `K:T`, giving a clash. If `K` does not object either, the allocation is complete EFX. Hence `K` strictly prefers some actual head of `U+z` to its old funded `T`.

### 2.3 The old `U` does not fund `K`

Suppose it did. Try instead appending `z` to `K:T`. A violation is an objection from `W`, `J`, or `D` to a triple head `X` of `T+z`. If the objector is `J` or `D`, then its funded `X` and `K`'s funded `U` clash. If the objector is `W`, assign

\[
W:X,\quad K:U,\quad J:B,\quad D:\{h\}.
\]

The packets are disjoint. `W` strictly improves and buys `U` even whole from its former `η_W=v_W(U)`. Its singleton comparisons to `B` are covered by `η_W>m_W`. Every other owner is funded and every ordinary triple is in `L`, so its pair heads are marker-cold. This is an eligible improvement or a four-funded partial. If there was no objector, the append was already complete. Thus `K` cannot fund `U`.

The strict `K` objection from §2.2 therefore has form

\[
z+M,\qquad M\subset U,\quad |M|=2,
\qquad v_K(z+M)>v_K(T)\ge f_K.
\]

### 2.4 `W` buys every actual head of `T+z`

If `v_W(T)>η_W`, use

\[
W:T,\quad K:z+M,\quad J:B,\quad D:\{h\}.
\]

If instead `v_W(z+N)>η_W` for a pair `N⊂T`, let `u` be the unique member of `U\M` and use

\[
W:u+N,\quad K:z+M,\quad J:B,\quad D:\{h\}.
\]

In the second allocation `v_W(u)≥v_W(z)` makes `W`'s gain strict. In either allocation `W` buys `K`'s new room even whole, because `z+M` is one of the `U+z` heads bought by `η_W`. The other needed comparisons are funded floors against marker-cold pair heads, bank atoms, or the empty head of `h`. Both allocations contradict the eligible maximum or no four funding. These two forms exhaust all heads of `T+z`.

### 2.5 The free good is weakly cheapest in `T` at `K`

Replace any `t∈T` by `z`, keeping `W:U`, `J:B`, and `D:h` fixed and freeing `t`. By §2.4, `W` buys the new triple even whole from `η_W`. The other two outside observers buy its pair heads from their funding floors. If the replacement increased `K`, its own outgoing comparisons and funding would persist. It would contradict the secondary maximum. Thus `v_K(t)≥v_K(z)` for every `t∈T`.

### 2.6 Final append

Appending `z` to `K:T` must fail. By §2.4 `W` cannot object, so an actual objector is `J` or `D`. If its funded head is `T`, it clashes with `K:z+M`. Otherwise it is `z+N`, for a pair `N⊂T`. Let `t` be the unique element of `T\N`. Then

\[
v_K(t+M)\ge v_K(z+M)>v_K(T)\ge f_K.
\]

The two disjoint triples `z+N` and `t+M` fund that actual objector and `K`, a clash. These cases exhaust every physical deletion, proving the lemma.

## 3. The nominated source exhausts the adjacent shared-sponsor case

Nominate the real `P` sponsor `W` fixed in §1. Put `S=U∪{z}` in its attained one-free source. Since `η_W>m_W`, its own room has at least two goods. Each funded ordinary continuer has at least two goods. Exactly eight ordinary goods are assigned, so `|U|` is 2, 3, or 4.

There can be no `W`-funded pair in `S`. Assigning that pair to `W` preserves its outgoing comparisons by increasing its receipt above `η_W`; the other funded rows can pay its new singleton heads. It would yield four-funded literal EFX. In particular `P` is not contained in `S`.

### Case `|U|=4`

The other two ordinary rooms both have size two. They must be two disjoint funded physical pairs, but the only two paid pairs `P,Q` intersect at `p`. Impossible.

### Case `|U|=2`

If one old continuer is a funded pair, it is `P` or `Q` and contains `p`. The disjoint three-set `S` then omits `p`. Its every pair head is globally unpaid, so append `z` to `U`, obtaining complete literal EFX.

Otherwise the old continuing rooms are two triples at distinct funded owners. If the append is not already complete, a funded observer rejects some pair head of `S`; that pair is `P` or `Q`. It cannot be `P`, by the preceding no-funded-pair-in-`S` argument. Thus it is `Q`. Both old funded triples avoid all of `Q`, contradicting the reserve lemma in §1.

### Case `|U|=3`

The old continuing widths are two and three. Let the actual two-good bank be `B`.

If `B=P`, the original fixed-bank argument applies: the seven-good complement `L` is globally pair-cold, and any two disjoint funded `L` triples at distinct rows other than `W` give four funding by giving `W` its funded `P` and the last row bare `h`. Thus §2's no-clash hypothesis holds.

If `B=Q`, its complement is likewise globally pair-cold, and §1 supplies the no-clash hypothesis. `W` need not fund `Q`: the proof of §2 never requires it after no-clash is established.

Select the finite secondary maximum without changing the actual `W` room, bank packet and owner, or bare holder. In either case the lemma in §2 contradicts the source. All widths are exhausted, proving the stated whole subcase.

## Reuse and audit

- The eligible maximum and the one-free source are the [Worksheet 3](../../../manuscript-drafts/replay-w3-complete/README.md) input.
- The five-step seven-good argument is the fixed-bank proof in [`exact-eight-flexible-bank-pair-cold-hand.md`](../../../analytical-continuation/exact-eight-flexible-bank-pair-cold-hand.md), with its funding premise isolated as the no-clash conclusion. Every subsequent recut and literal head comparison is written above.
- The special cofunded-bank dispatch agrees with [`one-author-matching-one.md`](../../../analytical-continuation/one-author-matching-one.md). It is used only when `W` really funds the fixed physical bank.
- No numerical sample, solver result, or certificate tape is used in this subcase.

**Residual relative to adjacent two keys:** when the payer sets are disjoint and only two rows are active, each pair has one different sole sponsor. That private/private adjacent case is not proved here.
