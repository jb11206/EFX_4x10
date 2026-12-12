# Pro prompt 36 — checked same-price hand reductions

These lemmas are part of the prompt-36 coverage audit. They do not assert closure of the other prompts. The source assumptions below are the standing inlet of prompt 36, supplied by prompt 3; the four-funded-seed exit belongs to prompt 2. No new normalisation or change of prices is made here.

## 1. Exact standing inlet and notation

There are four distinct labelled rows, a physical favourite good h, and nine ordinary physical goods I. All valuations are additive and nonnegative. Write f_i = v_i(h); every ordinary singleton is strictly cheaper than f_i. The actual selected profile is positive and subset-generic as stipulated in the task. A pair e is paid by i if v_i(e) >= f_i, and E_i is the set of such ordinary pairs; E is their union. The marked obstruction admits neither a complete literal EFX allocation nor a literal EFX partial allocation in which all four rows reach their own f_i.

For every nominee W, the stipulated attained source consists of disjoint rooms

    W:U, J:P, K:Q, B:{h}, spare z,

where the labels W,J,K,B are different, the nine ordinary goods are U disjoint-union P disjoint-union Q disjoint-union {z}, J and K genuinely fund their own markers, and

    max_x v_W(x) < eta_W = v_W(U) < f_W.

This source is literally EFX. Its upper bound applies to every eligible partial with W ordinary, one other row bare h, and the two remaining ordinary rows genuinely funded, with no restriction on the number of spare goods. Thus an eligible W receipt greater than eta_W is impossible, whether it remains deficient (maximality) or reaches f_W (four funds). We put S = U union {z}. Since |U| >= 2 and both continuing rooms have size at least two, 3 <= |S| <= 5.

An EFX comparison always concerns deletion of an actual physical good. A pair has singleton heads, a trio has pair heads, and a room of size four has trio heads. We never delete a fictitious or zero-free placeholder.

## 2. Elementary source and funding facts

**Lemma 2.1 (a W-paid pair in S exits).** If e is a W-paid pair contained in S, give W:e and leave J:P, K:Q, B:{h} fixed. W's new receipt is greater than its old eta_W, so all its old outgoing comparisons survive. Every other row has a true marker-funded receipt and can pay each singleton head of the new pair. All four rows now genuinely fund, contradiction. Therefore no pair in S is W-paid.

**Lemma 2.2 (three disjoint distinct-sponsor banks exit).** If three pairwise disjoint paid pairs have three different actual paying rows, assign the pairs to those rows and h bare to the fourth. Every ordinary owner funds; all rival pair heads are ordinary singletons, and the head of h is empty. Hence this is a true four-funded literal EFX partial. No padding, price perturbation, or source selection is involved.

**Lemma 2.3 (activity).** At a positive paid count there is an active row. If W were the only active row, both other ordinary keepers in its real source would need at least three goods: neither can fund a singleton or a pair. The lower bound |S| >= 3 and the nine-good total force |S|=|P|=|Q|=3. Append z to U. W's own receipt only increases, and every other row covers every new pair head of S because it pays no pair. This is complete EFX, contradiction. Thus the actual activity is two, three, or four.

**Lemma 2.4 (pairwise-intersecting physical edges).** A family of at least four distinct two-element sets that are pairwise intersecting has a common vertex. Indeed take ab and ac. Any edge omitting a must be bc. If bc occurs, every edge must meet ab, ac and bc, so is one of those three triangle edges. Otherwise all edges contain a. In particular a five-edge nonstar contains two disjoint edges.

**Lemma 2.5 (a triangle-free personal book is intersecting).** If a row pays two disjoint pairs, select a most expensive singleton among their four endpoints, say a in the first pair. The other paid pair cd satisfies v_i(c)+v_i(d) >= f_i, and v_i(a) is at least each of v_i(c),v_i(d). Consequently ac, ad and cd are all paid. Thus a row whose paid pairs lie in a triangle-free aggregate cannot pay disjoint pairs. This is a statement at the row's actual prices, not a feasibility assertion about an abstract book.

## 3. Fixed-bank, seven-good lemma: a full literal-head proof

The following is the fixed-bank special case of [the published flexible-bank hand theorem](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-eight-flexible-bank-pair-cold-hand.md). It is written out to make the source and secondary-choice hypotheses explicit.

**Lemma 3.1.** Let I=P disjoint-union L, where |P|=2 and |L|=7. Suppose every pair in L has value at most f_i at every row i, and W genuinely funds P. Suppose there is a real attained source

    W:U, J:P, K:T, B:{h}, spare z,

with U,T trios in L and L=U disjoint-union T disjoint-union {z}. Then the standing badness assumptions are contradictory.

**Secondary choice.** Keep the physical U and P and their actual owners W and J, and the bare-h owner B, fixed. Among the finitely many real one-free sources with these fixed choices select one maximising v_K(T). This family is nonempty because it contains the given source. The only later appeal to this maximum swaps one item of T for z while keeping all the fixed data. No maximum over an unrelated nominee or a separately selected owner is used.

**Clash observation.** Two disjoint L-trios funded by two distinct rows other than W are impossible. Give those trios to their true payers, P to W, and h bare to the remaining row. All four receipts fund. Trio heads are pair-cold in L, pair heads are singletons, and the singleton-h head is empty. Thus every literal comparison holds. This argument allows any two of J,K,B as the trio payers.

**First exchange inequality.** For each u in U, replacing u by z in W's room exposes only pair-cold L heads to the funded outsiders. If v_W(z)>v_W(u), W strictly improves and still buys all its old rival heads, producing an eligible improvement (or four funds). Therefore

    v_W(z) <= v_W(u)  for every u in U.                     (3.1)

Every physical trio head of S=U union {z} is consequently worth at most eta_W to W: it is either U, or U with one atom replaced by z.

**Append to W.** Appending z to U cannot be complete EFX. Only an outside row's comparison with a physical trio head of S can newly fail. J or B cannot strictly veto such a head: that would fund an S-trio disjoint from K's already funded T, giving a clash. Hence K strictly vetoes a trio head F of S, so

    v_K(F) > v_K(T) >= f_K.                                (3.2)

**K cannot fund U.** Try appending z to K's old T. Unless it completes, there is an actual strict veto by W, J or B of a trio head X of T union {z}. If K funded U and the vetoer were J or B, its funded X and K's U would clash. If the vetoer were W, use the disjoint physical rooms

    W:X, K:U, J:P, B:{h}.

W strictly improves from eta_W. It buys every head of K:U from eta_W=v_W(U), the bank heads from its singleton bound, and the empty h head. All other rows genuinely fund and buy pair-cold L heads or singletons. This is an eligible W improvement or four funds. Thus v_K(U)<f_K. In (3.2) the head F is therefore not U; write

    F={z} union M,  where M is a two-element subset of U.   (3.3)

**W buys every head of T union {z}, even as a whole.** If v_W(T)>eta_W, use

    W:T, K:({z} union M), J:P, B:{h}.

W's comparison with K's room holds because its whole value at W is at most eta_W by (3.1). All other heads are checked exactly as in the preceding eligible improvement. If instead a head {z} union N, with N a pair in T, has value greater than eta_W, let u_0 be the unique good in U minus M and use

    W:({u_0} union N), K:({z} union M), J:P, B:{h}.

These rooms are physically disjoint. By (3.1), W's new value is at least v_W({z} union N)>eta_W, and it buys the whole K room from eta_W. The funded outsiders buy all actual pair heads in L and singleton bank heads. Again this is impossible. We have proved

    v_W(X) <= eta_W for every physical trio head X of T union {z}. (3.4)

This includes the head T obtained by deleting z.

**Secondary inequality.** For any y in T, the replacement T-y+z has value at most eta_W at W by (3.4); hence W can pay all its heads. J and B pay its pair heads from their true floors. If v_K(z)>v_K(y), K's own funding and old outgoing comparisons survive strict improvement, and the result is another real one-free source with all fixed choices preserved. This contradicts the secondary maximum. Therefore

    v_K(y) >= v_K(z) for every y in T.                     (3.5)

**Final append.** Appending z to K cannot complete. By (3.4), W is not a vetoer, so an actual vetoer D is J or B. If the vetoed head is T, D:T and K:({z} union M) clash. Otherwise the vetoed funded head is {z} union N, with N a pair in T. Let y be the unique good in T minus N. By (3.2), (3.3), and (3.5),

    v_K({y} union M) >= v_K({z} union M) > v_K(T) >= f_K.

Thus D's funded trio {z} union N and K's funded trio {y} union M are disjoint L-trios, again a clash. All possible physical heads have been exhausted. This proves the lemma.

The proof only needs the explicitly stated weak pair-cold inequalities inside L; positivity and genericity enter through the stipulated attained inlet, not through an invented strict comparison. In particular every room and deletion above is physical.

## 4. Nonstar without distinct actual sponsors

**Lemma 4.1 (common payer, short proof).** Suppose E contains two disjoint keys e,f, but there are no two disjoint keys with different actual paying rows. The payer sets of e and f must both be the same singleton {W}. For any global key k disjoint from e or f, every payer of k is W. Otherwise k meets both, so it is a cross-pair on the four endpoints of e and f. Let l be the complementary cross-pair. If v_W(k)<f_W, addition gives

    v_W(l)=v_W(e)+v_W(f)-v_W(k)>f_W.

The pair l is then W-paid and disjoint from k. The no-distinct-sponsor assumption forces every actual payer of k to be W, contradicting v_W(k)<f_W. Therefore W pays every global key.

Moreover, a key paid by any row different from W meets every global key. Otherwise that outside payer and W, who pays the disjoint key, would be distinct sponsors.

**Lemma 4.2 (actual-source terminal).** Nominate the W of Lemma 4.1 at its real attained source. Lemma 2.1 makes S globally pair-cold, because W pays every global key. If |S|=3, append z to U: the new heads are globally cold pairs and every outsider has a true marker floor. If |S|=5, the two continuing rooms are disjoint genuinely funded pairs at distinct rows, contrary to the assumed absence of distinct sponsors. The remaining possibility is |S|=4, with an actual continuing pair P and trio T. The payer of P is outside W, so P meets every global key by Lemma 4.1. Its seven-good complement L is globally pair-cold, and W genuinely funds P. All hypotheses of Lemma 3.1 now hold, including its permissible secondary choice. Contradiction.

For an exact-five nonstar, Lemma 2.4 supplies the two disjoint keys. Thus **every** exact-five nonstar lacking a distinct-sponsor disjoint matching is excluded at the stated source. There is no activity, clique, or particular graph-type hypothesis. This closes the no-match joins without importing a three-active theorem into a two-active sector.

## 5. One full author on a star

**Lemma 5.1.** Suppose one actual row W pays every global key and the global graph has matching number at most one. Nominate W. Lemma 2.1 makes S globally pair-cold; width three appends. Width five would give two physically disjoint continuing paid pairs, impossible. At width four the real continuing pair P meets every global key (matching number at most one); its complement is pair-cold, and W funds P. Lemma 3.1 applies. This is the hand proof behind [one-author-matching-one.md](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/one-author-matching-one.md).

In particular the maximum-personal-height-five sector of a physical five-spoke star is excluded at any activity level.

## 6. Exact width dispatch for a star at the chosen witness

Fix the nominated maximum-height row and the one chosen real source required by the partition. A continuing room of size two is a globally paid pair and therefore contains the physical star centre. Both continuing rooms cannot be pairs, as they are disjoint. Consequently |S|=5 is impossible.

If |S|=4, the continuing widths are exactly two and three: this is the paid-old-pair predicate. If |S|=3, the continuing widths sum to six. The possibilities two and four (in either order) put the centre in the pair and outside S; every pair in S is then globally cold, so appending z to U completes EFX. Such a source cannot be bad. Therefore a bad width-three source has two continuing tripods: this is the no-old-pair predicate.

This proves the source-width dichotomy at the **fixed actual witness**, without changing its physical continuing owners. With at least three active rows, five edges and at most four rows force maximum personal height at least two and at most five. Heights two, three and four dispatch respectively to prompts 26/27, 28/29 and 30/31 using the foregoing dichotomy; height five is Lemma 5.1. At two active rows the maximum height is at least three; heights three and four dispatch to prompts 13–16, and height five is again Lemma 5.1.

## 7. Triangle with no three-good cover

At exactly five edges, choose a triangle H. There are exactly two other edges. If either touches H, two vertices of H can be chosen to cover H and that edge, and one endpoint of the other edge completes a three-cover. If both avoid H but meet each other, two vertices of H and their common endpoint give a three-cover. Thus failure of a three-cover forces the disjoint union of a triangle and two isolated edges.

A row cannot pay edges from different edge-bearing components. Indeed, if ab and cd are disjoint paid edges from different components, the cross-pairs ac and bd are globally unpaid, so

    2 f_i <= v_i(ab)+v_i(cd)=v_i(ac)+v_i(bd)<2 f_i,

contradiction. Choose one edge in each of the three components. Their actual payers are distinct, and Lemma 2.2 gives four funds. This is a same-price hand proof of the triangle/no-three-cover exit, at any activity level.

## Status and exact next step

The deductions in this file have been checked directly for disjointness, actual funding, eligibility, and every kind of physical head. They establish only the shared reductions used by prompt 36. The remaining work is to join the two-active 29-book complement and the at-least-three-active nonstar/nondiamond and certified diamond terminal sectors, with exact citations and source gates. The task's whole complement is not yet claimed closed by this file.
