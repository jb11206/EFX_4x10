# Worksheet 4 — shared partition, activity and structural exclusions

**Conditional theorem.** At the standing marked-source inlet, the conclusions below hold. The theorem does not assert a terminal implication or unrestricted four-agent, ten-good EFX existence.

The complete argument consists of this theorem and the three included proof modules:

| Module | Contents |
|---|---|
| [Activity and actual sponsors](proof/ACTIVITY_AND_SPONSORS.md) | At least two actual active rows; elementary common-payer reduction; full fixed-bank terminal; count-free actual-sponsor entrance. |
| [Geometric exclusions](proof/GEOMETRY.md) | All omitted geometric cells, including a direct fourteen-edge triangle-free bound for both activity classes; five-edge three-cover theorem. |
| [Deterministic source and case dispatch](proof/DISPATCH.md) | Fixed actual witness; star widths and heights; every count/author/source partition; ordered recognition of marked sixteen-edge scopes. |

The hypotheses are stated in §1 below. The three proof modules are bundled above.

## 1. Precise standing inlet

Let \(N\) be four fixed labelled agents, \(I\) nine fixed distinct physical ordinary goods, and \(h\notin I\) the tenth good. Fix one marked valuation profile throughout. Every \(v_i\) is finite, nonnegative and additive, and

\[
f_i=v_i(\{h\})>v_i(\{x\})\ge0\qquad(i\in N,\ x\in I).
\]

The positive subset-generic provenance of this profile is the inlet assigned to Worksheet 3. No marker is changed anywhere in this proof. For a physical bundle \(A\), define its literal head value at observer \(i\) by

\[
H_i(A)=\max\bigl(\{0\}\cup\{v_i(A\setminus\{x\}):x\in A\}\bigr).
\]

A physical partial allocation consists of pairwise disjoint bundles \((A_i)_{i\in N}\). It is **literal EFX** if \(v_i(A_i)\ge H_i(A_j)\) for every observer and target; adding the self-target inequalities is harmless by nonnegativity. A room at row \(i\) is **funded** if its actual value is at least \(f_i\). Complete means every one of the ten physical goods is assigned. The standing obstruction has neither a complete literal EFX allocation nor a literal EFX partial funding all four rows. The latter prohibition is an inlet, justified upstream by the separate funded-seed completion task; no partial is called complete here.

For each nominated row \(W\), the assigned inlet supplies a real attained one-free source. There are distinct remaining rows \(J,K,B\), physical ordinary rooms \(U,P,Q\), and a physical spare \(z\), with

\[
I=U\mathbin{\dot\cup}P\mathbin{\dot\cup}Q\mathbin{\dot\cup}\{z\},
\qquad (W:U,\ J:P,\ K:Q,\ B:\{h\})
\]

literal EFX, such that

\[
\max_{x\in I}v_W(x)<\eta_W=v_W(U)<f_W,
\qquad v_J(P)\ge f_J,\quad v_K(Q)\ge f_K.
\]

The attained value has the **actual eligible upper property**: a literal EFX comparison partial in which \(W\) receives an ordinary room, another row holds precisely \(\{h\}\), and the two remaining distinct rows have genuinely funded ordinary rooms cannot give \(W\) utility strictly exceeding \(\eta_W\). If the upstream definition of eligible includes deficiency, this assertion is read as its upper bound for deficient comparisons, together with the already assumed prohibition of four-funded partials for comparisons reaching \(f_W\). It is not a maximum over one frozen ownership pattern or one frozen spare. The inlet allows any spare count; all upper-bound comparisons in the fixed-bank terminal below are themselves one-free, possibly with a different spare.

Different nominated rows need not have compatible source rooms, continuing owners or spares. Their shared data are the actual profile, physical labels and vector \(f\). We never combine independently chosen rooms into an allocation without explicitly proving that allocation physical and literal EFX.

Define the actual paid books, graph, edge count, active count, and minimum physical vertex cover by

\[
E_i=\{e\subseteq I:|e|=2,\ v_i(e)\ge f_i\},\quad
E=\bigcup_{i\in N}E_i,\quad G=(I,E),\quad
q=|E|,\quad a=|\{i:E_i\ne\varnothing\}|,\quad \tau=\tau(G).
\]

A graph is a star if all its edges contain one physical vertex. A pair is counted once even if multiple actual rows pay it. A pair outside \(E\) is strictly below the corresponding \(f_i\) at every row; this follows from the definition and requires no genericity argument.

## 2. Theorem

Under precisely the standing inlet above:

1. **Actual activity.** There are two distinct actual active rows, so exactly one of \(a=2\) and \(a\ge3\) holds. The pairs witnessing activity need not be different.
2. **Actual sponsors.** If any two keys in \(E\) are physically disjoint, there exist disjoint physical keys \(e',f'\in E\) and distinct actual rows \(i,j\) such that \(e'\in E_i\) and \(f'\in E_j\). The output keys need not be the initially supplied two. In particular every nonstar with at least four keys has this genuine sponsor entrance.
3. **Empty geometric cells.** A star has at most eight edges; a graph with a physical cover of size at most two has at most fifteen edges; a triangle-bearing graph has \(\tau\ge2\). At this actual source a triangle-free paid graph has at most fourteen edges, independently of \(a\). Thus the omitted triangle-free cells at fifteen and sixteen are empty for both activity classes, and the two-cover cells at sixteen are empty. At exactly five keys, \(\tau\le3\).
4. **Actual star dispatch.** Fix a label order, choose the least actual row with maximum personal star height, and choose one attained source by the deterministic rule in the dispatch module. At a surviving five-star source exactly one of the following holds, with the two keeper roles interchangeable: \((|U|,|P|,|Q|)=(3,2,3)\), or \((2,3,3)\). A full payer of a nonempty pure star is impossible. Consequently maximum personal height is in \(\{3,4\}\) for two active rows and in \(\{2,3,4\}\) for at least three active rows.
5. **Shared logical partition.** Evaluating all predicates at these same prices and, when needed, at the one chosen physical witness, gives the disjoint and exhaustive dispatch into the boundary obligations and the printed leaves 13–128. Every unrecognised five-edge scope goes to Worksheet 36. For the at-least-three-active sixteen-edge three-cover sector, ordered recognition of the full documented all-core, mixed-positive and mixed-zero scope predicates, followed by their literal complement, gives prompts 124–127. No truth of an extra price or source gate is inferred from a terminal tape.

These are statements for every input satisfying the assigned inlet, not for a sample of feasible supports.

## 3. Proof of the theorem

### 3.1 Activity and sponsor entrance

The activity module proves that **for every nominee, some outside row is actually active**. If all its outside rows were pair-inactive, each genuinely funded ordinary keeper would need three goods. Together with the spare-inclusive nominee pool, the nine ordinary goods would split into three trios. Appending the spare to the nominee could fail only through an outside observer's strict veto of a physical pair. Its actual old bill is at least its own favourite price, so that veto is an actual paid pair at an outside row, a contradiction. Apply the statement first to any row and then to the active row obtained. This proves conclusion 1 without assuming \(q>0\).

For conclusion 2, suppose disjoint keys exist but no distinct-sponsor matching exists anywhere. The elementary complementary-pair argument in the activity module proves that one actual row \(W\) pays every global key and that any key paid by an outside row meets every global key. Nominate that \(W\). Its real spare-inclusive pool cannot contain a W-paid pair, because replacing its room by such a pair and retaining the genuine keepers and bare favourite produces four-funded literal EFX. The pool is therefore globally pair-cold. Its width cannot be three, since append would complete, or five, since the two funded keeper pairs would themselves give distinct sponsors. Width four leaves a fixed bank pair \(P\) paid by both \(W\) and its actual keeper, and a seven-good complement with every pair cold at every row.

The [fixed-bank terminal](proof/ACTIVITY_AND_SPONSORS.md#4-fixed-bank-terminal-with-all-literal-comparisons) proves this inlet impossible by displayed physical allocations and checks of every head. Its key strict invoice is against the continuing row's **actual old trio value**, not merely its marker. To obtain a rank inequality it explicitly recuts that same keeper's trio by making its cheapest atom in the trio-plus-spare the new spare. The proof verifies the new source, preserves \(W:U\), \(\eta_W\), the bank and both physical continuing owners, and reapplies source-universal lemmas with the new actual keeper bill. No secondary optimum or new attainment premise is used. This establishes conclusion 2.

Finally, pairwise intersecting two-element sets form a star or contain at most the three edges of a triangle: from \(ab,ac\), an edge avoiding \(a\) must be \(bc\), after which every edge meeting all three is one of those three. Hence a nonstar with at least four keys contains disjoint keys and receives the sponsor entrance. The argument makes no claim of two distinct payers for each arbitrarily prescribed disjoint pair.

### 3.2 The omitted geometry, including both activity classes

The [geometry module](proof/GEOMETRY.md) proves conclusion 3 without using the attained-source maximum. If one actual row pays two disjoint pairs, its maximum-valued endpoint forms two paid replacement pairs with the opposite pair, creating a triangle. Thus a triangle-free graph cannot have a three-edge matching: its three actual payers would necessarily be distinct, and the three pair rooms plus bare \(h\) at the fourth row would be four-funded literal EFX. Every target head in that allocation is a real ordinary singleton or the empty set.

A triangle-free graph on nine vertices with matching number two has at most fourteen edges. Its four matched endpoints induce at most four edges. The five unmatched vertices are independent and each has at most one neighbour in each matched edge, so at most ten edges cross to the matched endpoints. Matching number zero or one gives an even smaller bound. This proves the required fifteen/sixteen impossibility for every actual author population; no assertion proved only at three active rows is transferred to two active rows.

The remaining bounds count physical edges directly: a star has only eight possible mates, and a two-good cover admits seven edges from each cover vertex to the other seven goods and their one mutual edge, for fifteen in total. One vertex cannot cover a triangle.

For the five-edge three-cover assertion, the module first proves that any five-edge graph with no three-cover has a three-edge matching. If a maximum matching had two edges, its four endpoints would cover the graph; if deleting any one endpoint destroyed the cover, four distinct edges to unmatched vertices, in addition to the two matching edges, would force at least six edges. The triangle-free case now contradicts the preceding actual-payer argument. In the triangle-bearing case, no three-cover forces exactly a triangle and two disjoint detached edges. A row cannot pay in two different edge-bearing components, because the sum of its two paid inequalities contradicts the sum on two globally cold cross-pairs. One paid edge in each component therefore has three distinct actual sponsors and again gives four-funded literal EFX.

### 3.3 The actual star witness

The [dispatch module](proof/DISPATCH.md) fixes the row and one attained source before applying any source predicate. Existence of its choices follows from finiteness and the given attained-source promise, not from simultaneous compatibility of sources for different nominees.

The old ordinary widths sum to eight. The nominee has at least two goods, and each funded keeper at least two. Two funded keeper pairs would both contain the star centre and cannot be disjoint. If neither keeper is a pair, the widths are \((2,3,3)\). With one keeper pair the only numerical possibilities are \((2,2,4)\) and \((3,2,3)\). In the former, the nominee plus spare is a trio avoiding the centre, so all its heads are globally cold pairs and append completes. This rules out the missing pair-plus-quartet alternative by a literal EFX proof.

If some row paid the whole nonempty star, its real nominee pool would be globally pair-cold by the same paid-pair recut. Width three completes, and width five would require disjoint funded star pairs. At width four its genuine bank pair contains the centre and is paid by the nominee as well as its old keeper; the seven-good complement is globally pair-cold. This independently constructs the fixed-bank terminal's inlet and contradicts it. No disjoint-key premise is imported into this star argument. At five edges, \(5\le a\max_i|E_i|\) then gives the asserted surviving heights.

The module also supplies, if needed, a canonical actual append captor in the no-old-pair case, while retaining the original source. Temporary contradiction recuts are not substituted for the witness used to assign a leaf.

### 3.4 Exhaustion and disjointness

There are exactly \(\binom92=36\) possible physical keys. The integer regions and their assigned tasks are:

| Physical count | Assigned obligations |
|---:|---|
| 0, 1 or 2 | 5 |
| 3 | 6 |
| 4 | 7 |
| 5 | 13–36 |
| 6 | 37–46 |
| 7 | 47–57 |
| 8 | 58–67 |
| 9 | 68–75 |
| 10 | 76–83 |
| 11 | 84–91 |
| 12 | 92–99 |
| 13 | 100–107 |
| 14 | 108–115 |
| 15 | 116–121 |
| 16 | 122–128 |
| 17, 18, 19 or 20 | 8, 9, 10 or 11, respectively |
| 21–36 | 12 |

The boundary rows are assigned obligations, not additional claims that those boundary tasks are solved here.

For counts six through fourteen, first split \(a=2\) from \(a\ge3\), then triangle-free from triangle-bearing. Triangle-free splits into star and nonstar, with stars absent above eight. A triangle-bearing graph has exactly one of \(\tau=2,\tau=3,\tau\ge4\). At fifteen only triangle-bearing cells survive; at sixteen additionally \(\tau=2\) is impossible. At seven the two named covered triangle types have different numbers of nonisolated vertices and cannot be isomorphic; their complement is explicitly assigned to Worksheet 56. The dispatch module verifies their precise edge sets and covers.

At five, the printed two-active graph types are distinguished by their physical degree multisets and then by mutually exclusive actual book predicates. The star heights and one-source paired/unpaired predicates are exhaustive as proved above. The explicit at-least-three-active diamond predicates retain the exact activity, full-payer, indispensable-payer and certified-key gates. Worksheet 36 is the literal complement of the union of the named scopes. A failed additional gate therefore remains assigned; it is never erased by an unproved emptiness claim.

For the at-least-three-active sixteen-edge three-cover sector, let \(A,P,Z\) be existence of a genuine actual marked roster in the **full documented** all-core, mixed-positive, and mixed-zero categories, respectively. These mean category admission at the unchanged source, not success of a previously known terminal subcase. Use

\[
124:A;\qquad125:\neg A\land P;\qquad
126:\neg A\land\neg P\land Z;\qquad
127:\neg A\land\neg P\land\neg Z.
\]

Choose the least actual admissible roster within the first recognised category. These four Boolean alternatives are disjoint and exhaustive even if the physical cover, orientation, or roster is nonunique. As the [scope register, rows 124–127](case-scopes.json) permit, this is an explicit disjoint dispatch. Mixed-positive includes anchored and unanchored orientations; mixed-zero includes every actual sponsor/rank subcase. The empty/nonempty test is on actual paid-spoke sets, not on monetary prices. Conditions belonging only to a particular terminal proof are not silently made category gates, and recognition is never inferred from a proof tape. The complement is retained whenever the genuine documented category inlet is not established.

All alternatives are evaluated at one fixed market. This proves conclusion 5 and completes the theorem. ∎

## 4. Conclusion and dependencies

The activity and sponsor statements, the geometric exclusions for both activity classes and the deterministic physical-witness partition have now been proved at the stated inlet.

The source-normalisation theorem belongs to Worksheet 3 and is explicitly assumed here. The funded-seed completion theorem belongs to Worksheet 2. The terminal leaves and final unrestricted assembly retain their own obligations. None is supplied by the logical fact that every source receives a case label.

