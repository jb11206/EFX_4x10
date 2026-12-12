# Worksheet 9 — the two-active eighteen-pair exclusion

**Result.** The two-active part of Worksheet 9 is impossible. This is a written proof with a finite, integer-only combinatorial verification. Both independent implementations have been executed on every physical support candidate. No Lean or numerical solver is used.

The theorem is independent of the graph's minimum cover and does not assume a third active row. Its price assumptions are all at one unchanged marked profile.

## 1. Precise theorem

Let I be nine distinct ordinary goods and h a tenth good. Four labelled agents have positive additive values, with each ordinary singleton strictly below that observer's value f_i=v_i(h). Let E_i be the actual physical pairs of I whose values reach f_i.

Assume:

1. There is no complete literal EFX allocation and no literal EFX partial allocation giving every row at least its own f_i.
2. Exactly two rows, A and B, have nonempty paid-pair books.
3. Each row has no individually paid K4 and has at most ten paid pairs.
4. For each of A and B separately there is a genuine one-free designated source: the nominated row has an ordinary packet P, worth more than every ordinary singleton and less than its marker; two other rows have funded ordinary packets; the remaining row has bare h; the allocation is literal EFX and exactly one ordinary good is free.
5. The union E_A ∪ E_B has eighteen distinct physical edges.

Then these assumptions are inconsistent.

The eligible maximum that supplies the sources is used in the parent proof to justify their existence and the individual graph caps. The combinatorial argument below needs only the actual source properties just stated. It uses neither a padded-pool funding sign nor an intermediate-price interval. Pair funding may be weak; the strict inequalities needed below follow from a deficient receipt, an actual failed EFX comparison, or a strict degree comparison.

A row with no paid pair will be called *pairless*. Its funded receipt buys every ordinary pair. A packet *contains a paid pair* if some actual pair inside it belongs to the observer's book. A packet containing no A-paid pair will be called A-independent.

## 2. Actual source widths and owners

Nominate A and take its actual source. Row B must be an ordinary continuer.

Indeed, if B held bare h, the two ordinary funded continuers would be pairless. Each therefore has at least three goods, whereas A has at least two. There are eight assigned ordinary goods and one spare. Thus the continuing rooms are tripods and A's old room is a pair. Append the actual spare to A. A improves its old outgoing comparisons. Both continuing rows buy every new pair head because they are funded and pairless. If the resulting complete allocation fails EFX, bare B strictly prefers an actual pair head E to h. Assign B:E and A:h, retaining both old tripods. Both changed rows improve and preserve their old comparisons; new pair heads are ordinary atoms, bought by all funded rows. This is a forbidden four-funded partial. If there is no veto, the append is complete EFX. Both alternatives contradict assumption 1.

We may consequently write the source as

    A:P, B:V, K:T, D:{h}; actual spare z,

where K and D are the two pairless rows. Write S=P∪{z}. The sets S,V,T partition all nine ordinary goods. Their widths are exactly

| Padded source S | Old B room V | Old pairless room T |
|---:|---:|---:|
| 3 | 3 | 3 |
| 3 | 2 | 4 |
| 4 | 2 | 3 |

Every old ordinary funded room has at least two goods; T has at least three; P has at least two. These lower bounds and the nine-good total prove the table.

Both S and T are A-independent. For S, if a pair in S funded A, replace P by that pair. A improves to its marker, preserves every old outgoing head comparison, and the three funded peers buy the new atomic heads. This would four-fund. For T, any A-paid pair in it is contained in an actual head obtained by deleting a third physical good. That would contradict A's original EFX on a receipt below f_A. The same argument makes V A-independent whenever V is a tripod. When V is a pair, V is actually B-paid.

These conditions are necessary, not a claim that every combinatorial roster satisfying them is attainable. The enumerators retain all such rosters, including any that fail further genuine price conditions.

## 3. Sound comparisons obtained from pair books

For a row i, let d_i(g) be the degree of g in its actual paid-pair graph. If v_i(g)≤v_i(t), every paid neighbour of g other than t is also a paid neighbour of t. The possible edge gt contributes equally to the two degrees. Therefore

\[
d_i(g)>d_i(t)\quad\Longrightarrow\quad v_i(g)>v_i(t).
\]

The comparison routine, called "ge" in the bit-mask implementation and "buys" in the set implementation, returns a sufficient proof of v_i(X)≥v_i(Y), using only these rules:

- Cancel X∩Y, by additivity.
- Buy the empty set by nonnegativity.
- If there is an injection from the remaining Y into X matching each good to a strictly higher-degree good, add the resulting singleton inequalities. Extra X goods are nonnegative.
- A paid pair inside X buys any singleton, since every ordinary singleton is below f_i.
- A paid pair inside X buys any unpaid pair, whose value is below f_i.
- If X is a triple and Y a pair, and X contains a paid pair plus a third good strictly higher in degree than one member of Y, use that third good to buy that member and use the paid pair to buy the other member.

Each returned "true" is thus a proved weak inequality at the actual prices. A returned "false" means only that this deliberately incomplete menu has not proved the inequality. It is never used as an opposite price sign.

The two implementations independently realise the injection test. One sorts the two degree lists and compares the first |Y| entries of X with Y; the other explicitly constructs the injection by finite matching. Both first require |X|≥|Y|. No comparison of one agent's prices with another's is performed.

## 4. Two physical exit tests

The finite screen only rejects a source after proving one of the following exits or the append consequences in Sections 5–6.

### 4.1 Two paid reserves around a real pairless tripod

Suppose Z is an A-independent tripod actually funded at a pairless row. Seek an A-paid pair e and B-paid pair f, pairwise disjoint and both disjoint from Z. Check that f buys every B-paid pair head of Z by the comparisons in Section 3. Every other B head of Z is below f_B and is automatically bought.

Give e to A, f to B, Z to its actual pairless recipient, and bare h to the other pairless row. A buys Z's A-cold heads from its funded floor. B buys them by the explicit test. Both pairless rows buy every pair head from their funded floors. Every head of e or f is a singleton and bare h has only the empty head. All four fund, so this is impossible.

The program calls this test only with the actual old T when T is a tripod, or with a genuine pairless row's funded veto tripod. It never infers the funding of an arbitrary Z.

### 4.2 Complete the six goods outside the old pairless tripod

Let T be the actual old funded pairless tripod. Let U be a real B basis that funds B and buys every old T head. U may be the actual old V or a real strict B veto, whose value exceeds V.

Partition I\T into two tripods X,Y. Require:

1. X contains an A-paid pair.
2. The comparison routine certifies v_B(Y)≥v_B(U).
3. X buys each A-paid pair head of Y.
4. Y buys each B-paid pair head of X.

Unpaid heads need no extra check because X and Y fund their recipients. A buys every T head from its funded floor, since its old smaller receipt already bought those heads. B retains the budget supplied by U. The two pairless rows buy every new pair head. Hence

    A:X, B:Y, K:T, D:{h}

is complete literal EFX. The program searches all physical three-subsets X of the six available labels; Y is their physical complement. Thus the alleged exit is always a disjoint complete owner map, not an unlabelled menu.

## 5. Sources with |S|=3

Append z to A. Only B can veto a new pair head: K and D are funded and pairless, and A improves its outgoing budgets. Consequently, under no completion there must be a real pair E⊂S with

\[
v_B(E)>v_B(V)\ge f_B.
\]

If an A-paid pair Q is disjoint from E and T, the stock

    A:Q, B:E, K:T, D:{h}

four-funds. A and B improve their old receipts, so every old guard to T persists, even when T is a quartet. All new heads are atoms. Therefore an actual surviving E must leave I\(E∪T) A-independent.

The checker retains every B-paid pair E⊂S with that complement condition. Retaining pairs which are not actual strict vetoes only enlarges the possible source envelope.

If this list is empty, the source is impossible. If T is a tripod, the source is also impossible when the complete test in Section 4.2 succeeds using V as basis. It is likewise impossible when the complete test succeeds using E as basis for **every** retained E: it then succeeds for the actual strict veto. When T is a quartet the complete test is conservatively omitted.

Together with the two-reserve test on a tripod T, these are exactly the width-three rejections.

## 6. Sources with |S|=4: the ordered veto argument

Here V is a B-paid pair and T is the actual pairless funded tripod. Every head H of S is a physical triple; every pair head of H is A-cold because S is A-independent.

First apply the complete test using V. If it succeeds, there is already a complete exit.

Next consider a strict B veto H, so v_B(H)>v_B(V). Its new receipt funds B and retains every old T-head budget. If an A-paid pair Q is disjoint from H and T, then

    A:Q, B:H, K:T, D:{h}

is four-funded literal EFX. A improves; B improves; A buys H's cold pair heads; K,D are pairless and funded. Alternatively, the complete test with basis H may succeed. Therefore any real B veto must escape both these exits. The checker calls such a combinatorially surviving head a "B possibility".

**Only if all B possibilities have been excluded** may we conclude that B's actual old V buys every triple head of S. By nonnegativity it then buys all their pair subheads too. This is a derived same-price statement. It is not a padded-room funding assumption.

Under that no-B-veto conclusion, a bare-D veto H cannot survive: give D:H and A:h, retaining B:V,K:T. D improves from h, A improves from its deficiency, B buys H's pair heads from the just-established bound, and K is pairless and funded. Every old T guard persists. This is four-funded.

Thus if appending is still not complete, K must strictly veto a head H. Its new tripod is genuinely funded, as it exceeds the old funded T. Either of two tests now exits:

- The two-reserve test of Section 4.1 with Z=H.
- An A-paid pair Q disjoint from V and H, giving A:Q, B:V, K:H, D:h. A buys H's cold pair heads; B buys them by the no-B-veto bound; the pairless rows buy all new atomic heads.

Accordingly a surviving K veto must have no A-paid pair in I\(V∪H) and must fail the two-reserve test. The checker calls this a "K possibility".

A source is rejected when **both** the B-possibility and K-possibility lists are empty. It is retained if either list is nonempty. This ordering is essential: the K rule that retains V is not applied as an unconditional price licence while B may still veto.

This proves that every actual source must survive the screen. Every rejecting branch gives a complete physical EFX allocation or a four-funded physical EFX partial, with all literal heads checked above.

## 7. Two independent designated orientations

The A-designated source and B-designated source need not use the same bare holder, same pairless continuer, same packets or same spare. Apply Sections 2–6 separately to each.

An actual marked input must have a surviving source in **both** orientations. If either orientation has no surviving physical roster, that input is impossible. Neither implementation combines packets from different witnesses. In particular, no pairless owner from one orientation is identified with a pairless owner from the other.

## 8. Exhaustion of all actual two-active supports at eighteen

Let m_A=|E_A| and m_B=|E_B|. Since |E_A∪E_B|=18 and each m_i≤10,

\[
8\le m_A,m_B\le10.
\]

Choose an active row's two actual dearest ordinary goods p,q in decreasing price order. They form a paid pair. Every paid pair meets {p,q}: otherwise its two endpoints, together with p,q, form an individually paid K4 by additive replacement.

On the remaining seven goods let R be the paid mates of p and C the paid mates of q. Since p is at least as expensive as q, C⊆R. There are no other edges. Thus the actual book has exactly the form

\[
\{pq\}\ \cup\ \{pr:r\in R\}\ \cup\ \{qc:c\in C\},
\qquad |R|=r,\quad |C|=s,\quad 0\le s\le r\le7.
\]

Its size is 1+r+s. The bounds 8–10 give exactly eleven types.

Make **one common physical permutation** of I taking A's actual p,q to labels 0,1, its common mates to 2,…,s+1, its remaining p-only mates to s+2,…,r+1, and its remaining goods to the unused labels. This permutation moves the entire valuation profile and all witnesses together. It makes A canonical without changing any mathematical assertion.

B remains an arbitrary labelled book on those same nine physical labels. Enumerate every ordered pair of distinct B roots, every r-subset R of their seven remaining labels, and every s-subset C⊆R, over the same eleven types. Deduplicating identical edge sets loses no information needed by the proof: all comparisons used depend only on those actual edge sets. There are 70,065 distinct labelled B books.

For each of the eleven canonical A books and each of those B books, retain the candidate precisely when the physical union contains eighteen edges. There are 82,481 candidates. Each candidate is checked directly in the A orientation and, if needed, the independent B orientation. No graph-isomorphism quotient, sampled price, source catalogue or exploratory survivor list is read by either final checker.

The enumerators deliberately include any formal nested book which might fail additional valuation conditions. Such over-inclusion is harmless because each rejection is valid for every actual profile with those books.

## 9. Exhaustive result and independent replay

Both implementations produce the following exact table. "A rejects" means every source roster for nominated A is eliminated; "B rejects" is used only for candidates not already rejected in the first orientation.

| r | s | A edges | Union-18 candidates | A rejects | B rejects | Survivors |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 3 | 8 | 2,926 | 1,924 | 1,002 | 0 |
| 4 | 4 | 9 | 7,160 | 6,128 | 1,032 | 0 |
| 5 | 2 | 8 | 2,480 | 2,068 | 412 | 0 |
| 5 | 3 | 9 | 7,413 | 6,483 | 930 | 0 |
| 5 | 4 | 10 | 13,305 | 12,729 | 576 | 0 |
| 6 | 1 | 8 | 2,340 | 2,340 | 0 | 0 |
| 6 | 2 | 9 | 7,480 | 7,480 | 0 | 0 |
| 6 | 3 | 10 | 13,762 | 13,762 | 0 | 0 |
| 7 | 0 | 8 | 2,800 | 2,800 | 0 | 0 |
| 7 | 1 | 9 | 7,555 | 7,555 | 0 | 0 |
| 7 | 2 | 10 | 15,260 | 15,260 | 0 | 0 |
| **Total** | | | **82,481** | **78,529** | **3,952** | **0** |

The primary verifier represents physical sets by integer masks. The independent verifier uses frozensets throughout its graph and source logic, independently generates the labelled books, constructs source templates directly, and uses explicit degree injections. They agree in **every table cell**, not only on the final zero.

From this folder run:

~~~sh
python3 -I -B -S verification/verify_two_active.py
python3 -I -B -S verification/verify_two_active_independent.py
~~~

The first verifier's ordered-candidate transcript digest is

    ff00e70f24e0a8180271289c4b2efde6c8dd62e397291be4dab885fe93dbbefe

The independent set verifier's labelled-book digest is

    b5e10e4754e475573861a471780520905746a471c4e03994d5ed022ce7c0f29f

and its differently encoded ordered-candidate transcript digest is

    8bcdff51f3ab96419e91f179b27c37b2a078d52ae324cf3590d22c7f362eb8a8

The different transcript formats are documented in the code and summary; their hashes are not expected to coincide. The printed per-type counts do coincide. Both programs reject optimized execution and explicitly check the nonempty expected counts.

See the [independent summary](verification/two_active_independent_summary.json) and [independent proof of the source exclusions](verification/independent-proof-audit.md). The two programs above reproduce the separate tables.

By Section 8 every genuine two-active eighteen-pair input occurs in the finite envelope. By Sections 2–7 every genuine input has a surviving source in each appointed orientation. The exhaustive result says that no envelope member has both. This contradiction proves the theorem. ∎
