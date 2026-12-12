# Worksheet 50: seven funded pairs, at least three active rows, triangle-free nonstar

The [worksheet](README.md) starts at the **unchanged actual upper marker** and classifies eleven physical graphs. The [source lemmas](SOURCE-LEMMAS-READING.md) give the hand arguments behind the price conditions. The [graph record](VERIFICATION-READING.md) and [reader instructions](../../../manuscript-drafts/replay-pilot-w50/RECEIPT.md) identify the checked original graphs and their eight archive groups.

## 1. Precise statement and standing inlet

Let $N$ be four labelled agents, $I$ nine distinct ordinary physical goods, and $h\notin I$ a tenth physical good. The valuations $v_i$ are additive, finite and positive at the selected generic profile. Write
$$
 f_i=v_i(\{h\}),\qquad v_i(S)=\sum_{g\in S}v_i(\{g\}).
$$
The same physical good $h$ is a strict favourite for every row:
$$
 v_i(\{g\})<f_i\quad(g\in I).
$$
Use the ordinary subset-genericity stipulated by the standing inlet. Funding is always defined by the weak comparison below. No extra assumption that the original marker avoids ordinary subset sums is made. If a reused strict numerical source needs generic markers as well, Source Lemma 0 supplies a genuinely bad representative with every individual payer flag preserved.

A partial allocation is a four-tuple of pairwise disjoint physical subsets; some goods may be unallocated. It is **literal EFX** if, for all distinct agents $i,j$ and every actual good $g\in A_j$,
$$
 v_i(A_i)\ \ge\ v_i(A_j\setminus\{g\}).
$$
It is four-funded if $v_i(A_i)\ge f_i$ for every $i$. A complete allocation assigns all ten goods. No definition discards a good because it has value zero; positivity is a property of this standing inlet, not a different deletion convention.

Set
$$
 E_i=\{\{x,y\}\subset I:x\ne y,\ v_i(\{x,y\})\ge f_i\},
 \qquad E=\bigcup_{i\in N}E_i.
$$
Thus $E$ forgets authors but retains physical labels. A row is active when $E_i\ne\varnothing$. A star means that all edges have one common endpoint.

**Theorem 50.** At the genuine selected positive generic common-favourite inlet of this worksheet, there is no profile satisfying all of the following:
   
1. There is no complete literal EFX allocation and no four-funded literal EFX partial.
2. $|E|=7$, at least three rows are active, and $(I,E)$ is triangle-free and nonstar.

Equivalently, every input in this leaf has an allowed exit: a complete literal EFX allocation or a true four-funded literal EFX partial. The separate funded-seed completion theorem converts the second exit to a complete allocation when this leaf is assembled into the programme.

**Source interface imported from the standing inlet.** When assuming the absence in item 1, for every actually nominated row $W$ the genuine attained-source theorem supplies an eligible maximum $\eta_W$ with
$$
 \max_{g\in I}v_W(\{g\})<\eta_W<f_W,
$$
and an attained physical one-free source
$$
 W:R,\quad C:P,\quad K:T,\quad B:\{h\},\quad\text{free good }z.
$$
It is literally EFX; $C:P$ and $K:T$ are actually funded; $v_W(R)=\eta_W$. Eligibility is defined over **all** partial allocations with $W$ ordinary and deficient, another row bare at $h$, and the other two ordinary rows funded. Its maximum is not confined to one-free allocations. Source Lemma 3 derives the one-coordinate safe-lowering statement: replacing $f_W$ alone by any admissible generic $f'_W$ with
$$
 \eta_W<f'_W\le f_W
$$
preserves the two absences in item 1. Only the value of $h$ in row $W$ changes.

The actual same-marker attained source is supplied by [the designated-$\eta$ result](../../../frontier-package/designated-eta-complete/README.md), at the common inlet. The safe interval also has a [direct written restoration proof](../../../analytical-continuation/eta-relowering-physical-pair-stability.md#legality-of-one-coordinate-relowering). These are not premises about a padded room or a gap at the upper marker. No simultaneous selection of the physical owners in several independent designated sources is assumed. The numerical limbs below nominate one actual row at a time.

## 2. Individual paid books are stars at the actual marker

Fix an active row $i$, and choose an ordinary good $c$ of maximum value in that row. Suppose that $uv\in E_i$ avoids $c$. Then
$$
 v_i(c)+v_i(u)\ge v_i(v)+v_i(u)\ge f_i,\qquad
 v_i(c)+v_i(v)\ge v_i(u)+v_i(v)\ge f_i.
$$
Consequently $cu,cv,uv\in E_i\subseteq E$, a physical triangle. This contradicts triangle-freeness.

Thus **every edge of $E_i$ contains $c$**. In particular:

- one actual row cannot pay two physically disjoint pairs;
- every nonempty individual book has the star form used in the original support enumeration;
- no individual paid $K_4$ is possible.

This argument uses the row's actual prices. It invokes neither an $\eta^+$ normalization nor an external no-$K_4$ theorem.

## 3. The physical graph has matching number at most two

Suppose there were three pairwise disjoint edges $e_1,e_2,e_3\in E$. Choose a true payer $i_k$ of each edge. The three payers must be distinct by Section 2. Give $e_k$ to $i_k$, and give bare $h$ to the fourth agent.

This physical partial allocation is four-funded. Each head of any ordinary pair is one ordinary singleton, priced strictly below the observer's own marker. The head of bare $h$ is empty. Every observer owns at least its marker and therefore buys **every** such literal head. Hence the partial allocation is EFX and contradicts item 1.

Therefore the matching number $\nu(E)\le2$. In particular the original catalogue's no-rainbow paid-pair condition is satisfied by a physical allocation argument, with actual distinct authors. Distinct sponsorship has not been inferred merely from an abstract matching.

## 4. Bipartiteness and the two-good cover

Suppose first that the graph is not bipartite, and take a shortest odd cycle. Its length is not three, since the graph is triangle-free. A cycle of length at least seven has three disjoint edges, contradicting Section 3. The shortest odd cycle must therefore have length five.

There are seven edges in total, so there is an edge not among those five cycle edges. It cannot have both endpoints on the cycle: every chord of a five-cycle creates a triangle. If it has exactly one endpoint on the cycle, the remaining four cycle vertices form a path with a two-edge matching. If it has no endpoint on the cycle, take any two disjoint cycle edges. In both cases the extra edge and those two cycle edges form a three-edge matching. This is again impossible. The graph is bipartite.

For completeness, the matching-cover fact needed here has the following short proof. Let $L,D$ be the two sides of a finite bipartite graph, and let $M$ be a maximum matching. Starting at all unmatched vertices of $L$, reach vertices by alternating nonmatching edges from $L$ to $D$ and matching edges back to $L$. Write $Z$ for the reached set. No unmatched vertex of $D$ is reached, since an alternating path to one would augment $M$. Each matched edge has either both endpoints reached or neither reached. Every unmatched left vertex is reached. It follows that
$$
 C=(L\setminus Z)\cup(D\cap Z)
$$
contains exactly one endpoint of each matched edge and no unmatched vertex, so $|C|=|M|$. It covers every edge: an uncovered edge would go from a reached left vertex to an unreached right vertex, contrary to alternating reachability (including the matching-edge case). Thus a cover of size $|M|$ exists.

Applying this fact gives a cover of at most two physical goods. Since $E$ is nonempty and nonstar, a one-good cover is impossible. The minimum cover size is exactly two. This proves the needed cover entrance **at the actual upper marker**. It also reproduces, in the present scope, the argument in [the actual triangle-free shape note](../../../frontier-package/TRIANGLE-FREE-PAIR-SHAPES.md).

## 5. Exhaustion of the eleven nonstar shapes

Choose cover goods $x,y$. Every edge either is $xy$ or joins one of these two goods to a good outside the cover. Let:

- $l,r$ be the numbers of private neighbours of $x,y$, ordered so $l\le r$;
- $s$ be their number of common neighbours;
- $e\in\{0,1\}$ record whether $xy$ is an edge.

Then
$$
 l+r+2s+e=7,\qquad es=0,\qquad 2+l+r+s\le9.
$$
The second condition is triangle-freeness. All remaining ordinary goods are genuine isolated vertices.

If $e=1$, then $s=0$ and $l+r=6$. A zero private side would make a star. Thus the possibilities are $(l,r)=(1,5),(2,4),(3,3)$.

If $e=0,s=0$, both private sides must be nonzero, and $l+r=7$. This gives disconnected stars with sizes $(1,6),(2,5),(3,4)$.

If $e=0,s=1$, then $l+r=5$. The possibilities $(1,4),(2,3)$ are new. The representation $(0,5)$ is already the adjacent $(1,5)$ graph: replace the centre with no private neighbours in the chosen cover by the common neighbour.

If $e=0,s=2$, then $l+r=3$, yielding $(0,3),(1,2)$. If $e=0,s=3$, then $l+r=1$, yielding $(0,1)$. No $s\ge4$ is possible.

Here is the exhaustive physical-key table. An entry such as 06 means the actual pair $\{0,6\}$; every key is completed to nine ordinary labels, including isolates. The identifiers are local to this proof.

| ID | Cover description | Exact physical key used for the cited exclusion |
|---|---|---|
| A15 | Adjacent centres; private $1,5$ | 06 17 27 37 47 57 67 |
| A24 | Adjacent centres; private $2,4$ | 06 16 27 37 47 57 67 |
| A33 | Adjacent centres; private $3,3$ | 01 02 03 04 15 16 17 |
| I141 | Independent centres; private $1,4$, one common | 05 17 27 37 47 56 67 |
| I231 | Independent centres; private $2,3$, one common | 06 16 27 37 47 56 57 |
| I032 | Independent centres; private $0,3$, two common | 06 16 26 34 35 46 56 |
| I122 | Independent centres; private $1,2$, two common | 05 16 26 35 36 45 46 |
| I013 | Independent centres; private $0,1$, three common | 05 14 15 24 25 34 35 |
| D16 | Disconnected stars; sizes $1,6$ | 01 28 38 48 58 68 78 |
| D25 | Disconnected stars; sizes $2,5$ | 02 12 38 48 58 68 78 |
| D34 | Disconnected stars; sizes $3,4$ | 03 13 23 48 58 68 78 |

Thus there are eight connected and three disconnected nonstar shapes. Exhaustion, rather than a count of previously solved catalogue entries, is what is needed for the proof.

A graph isomorphism in this table is a bijection of the **physical ordinary goods**. Transport the valuations, source packets, free good and owners along that same bijection, fixing the agents and $h$. Additive values, literal deletion, every payer flag, badness, eligibility and EFX are preserved. This is a coordinate renaming, not a numerical price change or a new choice of continuing owner.

## 6. The eleven applicable original-price exclusions

The following are the precise reused results. Each is a **whole original-price physical-graph exclusion**, not merely the assertion that some numerical boards are unsatisfiable.

If any original marker has an equality excluded by a numerical source's genericity convention, first use Source Lemma 0. Badness is open in the marker vector because there are only finitely many physical owner maps and each successful EFX/funding system is closed. Lower every marker sufficiently slightly to stay inside that bad neighbourhood, remain above all its originally cold pair prices and singleton prices, and avoid the finite equality set. Every originally weakly paid pair is then strictly paid, while every cold pair stays cold. The entire labelled support and this same eleven-shape classification persist. Select the genuine designated sources afresh at that actual bad profile. This establishes the strict-source entrance without assuming that a nearby price keeps its payers or that an old source keeps its owner.

Their common inlet is: positive ordinary subset-generic additive values, a strict generic common physical favourite, at least three actual pair-active rows, the indicated exact physical graph, and absence of both complete literal EFX and a weak four-funded literal EFX partial. The designated-source limbs use the genuine actual attained-$\eta$ interface of Section 1. The component audit notes and earlier complete replays at the stated scopes verify the source-to-terminal joins.

| IDs | Exact original-price statement and its proof package |
|---|---|
| A15 | [Adjacent private (1,5)](../../../analytical-continuation/funded-pair-7-original-graphs/adjacent-private-one-five/README.md), opening theorem and its whole-original source note in the archived package |
| A24 | [Adjacent private (2,4)](../../../analytical-continuation/funded-pair-7-original-graphs/adjacent-private-two-four/README.md), opening theorem and the archived SOURCE-BOUNDARY note |
| A33 | [Balanced adjacent (3,3)](../../../analytical-continuation/funded-pair-7-original-graphs/adjacent-balanced-three-three/README.md), whole-graph README, the three source roles, and the archived tested-marker and continuing-receipt lemmas |
| I141 | [Original-price ledger](../../../analytical-continuation/funded-pair-7-original-graphs/README.md), “Sixteenth whole graph: independent centres of degrees two and five, one common leaf”; asymmetric-single-shared-leaf whole archive |
| I231, I032 | [Two independent original graphs](../../../analytical-continuation/funded-pair-7-original-graphs/two-independent-original-graphs/README.md), both whole-graph statements and the separate hand-source/role joins in the archive |
| I122 | [Original-price ledger](../../../analytical-continuation/funded-pair-7-original-graphs/README.md), “Fifteenth whole graph: independent centres with two common leaves”; independent-centres-two-common whole archive |
| I013 | [Four recovered original graphs](../../../analytical-continuation/funded-pair-7-original-graphs/recovered-four-more-original/README.md), the independent-centres-with-three-shared-leaves row; only its connected-shared-three whole subarchive is used |
| D16, D25, D34 | [Recovered original graphs](../../../analytical-continuation/funded-pair-7-original-graphs/recovered-nine-original/README.md), the three disconnected-star entries; their actual inner JOIN and COMPONENT-SOURCE statements and the three-star replay are used |

The exact byte identities and replay commands are recorded in [the graph record](VERIFICATION-READING.md); no numerical search output is used as a proof.

### Source and price assumptions: why they hold here

1. **Actual prices and badness.** These are the standing inlet and the contradiction assumption in Section 1, not a property inferred from an abstract support.
2. **Activity.** At least three actual active rows is explicitly part of this leaf. Attainment of $\eta$ is not used to infer it.
3. **Individual masks, no individual $K_4$, and no rainbow stock.** Sections 2–3 supply these at the same prices. Section 4 supplies the physical cover. Therefore no global no-$K_4$ argument or outside-catalogue cover theorem is needed.
4. **Actual designated source.** A proof nominates an actual row using the support/role rule of its graph. The standing inlet supplies its own attained source. Choose a finite secondary maximum among one-free sources with the same physical deficient packet $R$, as justified in Source Lemma 2. The old continuer is the one in this chosen source. Different nominations are never required to share an old owner.
5. **Tested price used inside some archives.** Source Lemma 3 derives the one-row right-gap representative above the maximum of $\eta_W$ and *all personally cold pair prices*. This preserves all original payer flags and the entire eligible source family. It is a legal internal reduction from an arbitrary original upper-marker obstruction. It does not assume that the original marker already had that gap.
6. **Native-domain and continuing-veto filters.** Source Lemma 4 proves the actual two-sponsor pair lemma in this triangle-free leaf, with every physical head checked. This supplies the bank-native restriction where short archival summaries only named it. It does not use the unsafe bare-holder/old-wide-room swap flagged in [the premise audit](../../../SOURCE-PREMISE-AUDIT.md).
7. **Other hand limbs.** The cited packages use actual funded-bank caps, scalar/retaining two-row cuts and [capped three-agent eight-good insertion](../../../analytical-continuation/three-agents-eight-goods-with-capped-initial-receipts.md). Source Lemmas 1 and 5 record the marker repair and bank-cap/head-guard interfaces. The insertion theorem's hypotheses are exactly the real two-row EFX cut, common favourite, and capped seed floors stated there. They require neither a hypothetical paid alternative nor simultaneous repricing.
8. **Noncircular payer-changing role opening.** I032's W15 source limb separately reduces a particular remaining interval to the W31 original-price limb on the same physical graph. That limb is proved first. At that crossing the new designated source is selected afresh; no claim that the old source or W's payer mask survives that crossing is made. This is different from the mask-preserving tested-price step. The graph-specific archived proof and [component audit](audits/catalogue-READING.md) check the order and interval.

### Two archival wording issues resolved in this application

The historical recovered-nine outline interchanged the English captions of the $2+5$ and $3+4$ stars. Table 1 uses the actual inner theorem keys. The outer $2+5$ key 07 17 28 38 48 58 68 maps to D25 by the ordered permutation
$$
 (0,1,3,4,5,6,7,2,8).
$$
The outer $3+4$ key 07 17 27 38 48 58 68 maps to D34 by
$$
 (0,1,2,4,5,6,7,3,8).
$$
An ordered permutation lists the image of 0 through 8.

The generic disconnected SOURCE-LICENCES prose also contains a stale uniqueness sentence about a maximum row. Its shape-specific COMPONENT-SOURCE selection and independently regenerated support sets allow tied maximum-height rows. The proof uses that tie-permitting selection: choose one actual maximal row by the specified physical orbit priority and retain all compatible companion books. For example the star3-star4 b056 support list contains (56,1,6,112), with two height-three rows. No uniqueness premise is imported.

Finally, the inner I013 proof uses key 03 04 05 12 13 14 15. Its ordered relabelling
$$
 (4,5,0,1,2,3,6,7,8)
$$
is exactly the I013 table key. The three isolated ordinary goods remain physical.

## 7. Source-to-terminal implication and conclusion

Assume an input to Theorem 50 exists. Sections 2–5 place its actual paid graph in one of the eleven rows of Table 1. Apply the physical relabelling for that row. Section 6 and the source lemmas show that the resulting actual profile satisfies the corresponding original-price theorem's full inlet.

If that theorem's hand limb applies, its stated literal construction yields complete EFX or a four-funded literal partial, contradicting Section 1. Otherwise select the actual nominated source and the licensed tested representative required by that graph. The independent support and physical-room census contains this source. The source lemmas make all of its grounded clauses true. Actual linear comparisons then give a Boolean truth assignment to the numerical board, while the checked integer/RUP certificate proves that board unsatisfiable. The soundness of this last implication, including physical allocation words and strict complements, is spelled out in [the graph record](VERIFICATION-READING.md).

The contradiction is obtained at a profile whose badness is preserved by the proved generic selection or safe-lowering step. There is no attempt to transport an allocation back across an unjustified price change. Every input profile and every actual source selected under the licensed primary and secondary rules is covered, and no residual shape, height, support book, payer role or marker interval remains in this leaf. This proves Theorem 50. $\square$

**Verification boundary.** The eleven graph exclusions combine hand arguments with exact finite evidence. The designated-source theorem and the funded-completion implication are shared inputs; they are not consequences of replaying the graphs. The triangle-bearing cases and the remaining seven-pair profiles are outside this worksheet.
