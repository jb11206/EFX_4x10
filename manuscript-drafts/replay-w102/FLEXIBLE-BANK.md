# Pairquiet seven-good reserve: actual one-free appendix and flexible-bank theorem

## General hand lemma (strict prices only in provenance, no strict tie rule in the hand argument)

Let four additive nonnegative rows W,J,K,B have a common favourite h; marker m_i is v_i(h), hence every ordinary atom costs at most m_i. The nine physical ordinary goods split into a real pair P and a seven-good set L. Suppose:

- Every physical pair in L costs at most the marker at every row.
- There is a genuine one-free literal EFX source W:U, J:P, K:T, B:{h}, spare f, with U,T disjoint physical trios in L and L their union plus f. J:P and K:T genuinely fund their markers; W's utility is η, at least its largest ordinary singleton.
- η is the maximum eligible W receipt: if a partial literal EFX map has one row bare h, two other separate ordinary rows genuinely funded, and W's ordinary utility exceeds η, that is impossible, either because W is still deficient and η was maximal, or because W funds and it is a forbidden four-funded partial. No restriction is imposed on the number of spare items in the comparison map. Among the genuine sources with fixed old physical W:U and exactly one free ordinary item, the continuing other receipts are chosen to maximise their actual sum.
- There is no complete literal EFX map or four-marker-funded literal EFX partial.
- **Flexible W bank:** for each actual x in L, W truly funds some physical pair inside P∪{x}. The pair may depend on x. A sufficient simpler condition is that W genuinely funds P. It is not required that any second outside row buy P.

Then no such source exists. All sums and funding markers are actual and never move.

Call two disjoint true funded L trios at distinct rows both different from W a **clash**. This is impossible: exactly one label x in L lies outside those six goods, so give W its actual funded pair inside P∪{x}, give each funding row its actual trio, and h bare to the last row. All three ordinary receipts fund; trio heads are L pairs, and the actual bank's heads are singletons. Thus this is a literal four-funded EFX partial. Note the one leftover x always exists with the same size, regardless of which outsider owned P or h.

Let S=U+f. Replacing any u∈U by f with the other rooms fixed exposes only marker-cold L pair heads at J,K,B. If W strictly increases its value, it continues to pay all its old rival heads. Thus genuine maximality forces v_W(f)≤v_W(u) for every u∈U. In particular W buys every physical S head even as a whole from η: either U itself or f+two U atoms, with the latter exchanging f for an at-least-as-dear deleted atom.

1. **Append to W.** J or B cannot veto a physical S head from their real P or h; a strict veto would give that outside row a truly funded S trio disjoint from the old K:T. That is a clash. If K too had no veto, appending f to W would give complete literal EFX, since only heads of W's growing receipt are new. Hence K strictly vetoes an actual S trio from its old truly funded T.

2. **K cannot fund U.** Try appending f to K; if that completes there is already a contradiction. Otherwise there is an actual veto at W, J, or B of some physical head X of T+f. If K funded U and J or B vetoed X, K:U and that outsider:X would clash. If K funded U and W vetoed X from η, use W:X, K:U, J:P, B:h. W strictly improves and buys every literal K head from its gain over W(U)=η; all other comparisons are funded floors versus actual cold L pair heads or atoms. This is a genuinely eligible W improvement or four funds. Therefore K(U) is strictly below its marker. Its first veto in step 1 must be the physical trio f+M, with M a pair of U, not U itself.

3. **W buys every literal head of T+f.** If W vetoes the actual old T whole, give W:T, K:f+M, J:P, B:h. This is disjoint. If W instead vetoes f+N, with N a pair of T, let z be the unique U\M atom and give W:z+N, K:f+M, J:P, B:h. In both cases W strictly improves from η (in the second, W(z)≥W(f)), buys K's room even whole from η by the preceding S-head bound, and covers the singleton bank heads because η was at least its largest ordinary singleton. The funded outsiders cover all actual rival heads because both trios lie in pairquiet L and P is atomic-headed. Again this is an eligible genuine improvement or four funds. This covers the head obtained by deleting f as well as each head obtained by deleting a physical T atom.

4. **Secondary K rank.** For any y∈T, replacement by f in K's own room has W paying that new trio even whole by step 3. The two other rows J,B buy its literal L pair heads from their old funded receipts. If K(y)<K(f), K's own funding and outgoing comparisons survive strict improvement, and no room but K's changes, so this is a genuine one-free source with W:U fixed and a strictly better continuing sum. Thus K(y)≥K(f) for every y∈T.

5. **Finish.** Appending to K cannot complete, so there is a real veto and W is not a vetoer by step 3. If J or B vetoes the actual head T, the vetoer:T clashes with K:f+M. Otherwise its actual vetoed funded trio is f+N. Set y to the unique physical member of T\N. K(y+M)≥K(f+M)>K(T), by step 4, so the actual outside vetoer on f+N and K on y+M clash. This is the last option.

Every literal head was checked; this hand result does not require removing zero-value goods, and with these explicit hypotheses weak price comparisons work including zeros. The [actual designated-deficit source](../replay-w3-complete/W3.tar.xz) is the provenance for η and the secondary one-free choice; the conclusion is not an unrestricted 4×10 theorem.

Only the general hand lemma above is used in [Section 6 of Worksheet 102](PROOF.md). No separate exact-eight transfer, no-clique assumption or assertion of a third active agent is required.
