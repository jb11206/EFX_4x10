# Worksheet 40: source and marker lemmas

**Checked written lemmas; independently reviewed 2026-12-05.** These lemmas explain source licences used by the ten-graph dispatch. They do not change the standing hypotheses or claim the unrestricted theorem.

All bundles below are physical sets. Additive values are nonnegative; when strict inequalities for the favourite or source are used they are stated. Literal EFX tests every actual deletion, regardless of the observer's value for the removed good.

## A. Ordinary three-room stock is impossible in a bad profile

Suppose there is no literal EFX partial allocation funding all four agents at their own favourite values $f_i=v_i(h)$. Then there do not exist three disjoint ordinary bundles, assigned to three distinct agents, which are mutually literal EFX and funded for those three agents.

**Proof.** If such triples existed, choose one using the smallest total number of ordinary goods. Let $b$ be its missing agent. If bare $h$ at $b$ buys every literal head of its three rooms, adding bare $h$ produces the forbidden four-funded partial.

Otherwise some actual head has $b$-value greater than $f_b$. Among all actual heads of all three rooms choose one $H=X_j\setminus\{g\}$ of greatest $b$-value. Replace the room at $j$ by $H$ at $b$, retaining the other two rooms. The new owner $b$ funds $H$ and buys every head of the retained rooms by the choice of $H$. Each retained owner previously bought the entire set $H$, since it was an actual head of its former rival $X_j$; by nonnegativity that owner buys every head of $H$. The retained owners' mutual comparisons are unchanged. This is a funded, mutually literal-EFX triple using exactly one fewer physical good, a contradiction. ∎

This is the precise licence for denial of “stock” allocation words; an arbitrary bare-holder swap is not asserted.

## B. No ordinary eta-stock at a genuine eligible maximum

Fix a designated agent $d$. At the original bad profile let $\eta$ be an upper bound on $d$'s ordinary receipt in every eligible literal EFX partial with the other three agents funded at their original markers. Assume $\eta<f_d$. There cannot exist either of the following kinds of mutually literal-EFX ordinary triples:

1. a triple containing $d$, where its receipt has $d$-value strictly greater than $\eta$, and the other two recipients are funded at their original markers;
2. a triple not containing $d$, where all three recipients are funded at their original markers.

**Proof.** Minimise the total number of assigned physical goods over the union of these two classes, if the union is nonempty. Let $b$ be the missing agent. If bare $h$ at $b$ buys all heads, add it. In class 1 this is an eligible partial giving $d$ more than $\eta$; if it also funds $d$, it is already forbidden four-funded stock. In class 2 it is a four-funded partial, since $b=d$. Both are impossible.

If $b$ vetoes a head, use exactly the maximal-head replacement from Lemma A. When $b\ne d$, it receives a funded room: replacing a non-$d$ owner keeps class 1, while replacing $d$ enters class 2. When $b=d$, its new room costs strictly more than $f_d>\eta$, so the replacement enters class 1. In every case the ordinary triple remains mutually literal EFX and uses one fewer good. This contradicts minimality. ∎

## C. Safe lowering of one actual favourite

Keep all ordinary values and all other agents' valuations fixed. Suppose the original profile has neither complete literal EFX nor a four-funded literal EFX partial. Let $\eta_d$ be the actual designated eligible maximum from Lemma B and assume
$$
\max_{g\in I}v_d(g)<\eta_d<t\le f_d.
$$
Replace only $v_d(h)=f_d$ by $t$. Then the new profile also has no complete EFX and no four-funded EFX partial.

**Proof.** Suppose either forbidden allocation existed at the new profile.

If $d$ receives $h$, raising its value back to $f_d$ only increases $d$'s own receipt; its rivals do not contain $h$, and other rows' valuations have not changed. Thus a new complete allocation is an old complete allocation; a new four-funded partial is an old four-funded partial.

Suppose $d$ does not receive $h$. If $h$ is absent or bare, every EFX comparison by $d$ is unchanged, because the sole deletion head of bare $h$ is empty. A complete allocation is therefore complete EFX at the old profile. For a four-funded partial, $d$'s ordinary value is at least $t>\eta_d$, and all other receipts have their original funding, giving an eligible original partial forbidden by the definition of $\eta_d$.

The remaining case has $h$ together with an actual companion in another agent's room. Deleting that companion shows that each of the other three recipients receives at least its new marker. Those three ordinary rooms are mutually literal EFX, contain $d$ with value at least $t>\eta_d$, and fund the two other ordinary recipients at their original markers. They are the forbidden class-1 eta-stock of Lemma B. ∎

**Why deleting companions alone would not prove this.** Simply shrinking the mounted-$h$ room to bare $h$ could lower its owner's budget below the heads of other wide rooms. That tempting shortcut is invalid. The eta-stock argument above is the repair.

## D. Preservation of the designated eligible source family

Under Lemma C, the entire eligible family for the **same designated row $d$** is unchanged.

Indeed an eligible partial has $d$ ordinary and the other three rows funded. At either bad profile it cannot have $h$ mounted with a companion: $d$'s EFX comparison after deleting that companion would also fund $d$, giving a forbidden four-funded partial. Thus its $h$ is absent or bare. All EFX comparisons and every other row's funding condition are then independent of $v_d(h)$. This proves equality of the eligible families, not just equality of the two optimum values.

In particular $\eta_d$, an attained physical $d$-packet, and the one-free sources realising that exact packet can be preserved. A secondary maximum over the other three actual receipts, with the $d$-packet fixed, is also preserved: those other rows' values and marker units are unchanged. Such a maximum exists because the family of physical allocations is finite.

This statement does **not** identify an independently chosen source at another designated row with the old source. Its custody and its optimum may differ.

## E. A graph-preserving one-row selection

Let $E$ be the current physical paid-pair union and let
$$
Q_d=\max\{v_d(e):e\in\tbinom I2,\ e\notin E\},\qquad
L_d=\max(\eta_d,Q_d).
$$
For Worksheet 40 the maximum is over thirty absent physical pairs. Every absent pair is strictly below $f_d$, and $\eta_d<f_d$; hence $L_d<f_d$.

Choose $t$ strictly above $L_d$, strictly below $f_d$ and below every ordinary subset value strictly greater than $L_d$. This is possible by finiteness. The open interval also permits avoiding all finitely many forbidden marked ties. By Lemmas C and D the profile remains bad, its $d$-eligible source family is unchanged, and $h$ remains its strict favourite. At this selected profile,
$$
v_d(U)\ge t\quad\Longleftrightarrow\quad v_d(U)>L_d
$$
for every ordinary subset $U$.

Every pair formerly paid at $d$ still pays, and no globally absent pair can become paid, since its value is at most $Q_d<t$. Thus the global **physical graph** is unchanged, and every originally active row stays active. Some additional already-global keys may acquire $d$ as a sponsor. Any proof using this selection must dispatch those new genuine books, rather than assume the original payer book survives.

The G40 stage order does exactly that: height-five and height-at-most-two are independent; the pure stages precede mixed four; mixed four precedes mixed three. New paid keys at a selected row invoke an earlier proved height or the separately checked raw successor. No conclusion about funding at the selected marker is silently transported back to the original marker, and no upper-$\Gamma$ nearness is assumed.

### Fully marked genericity, if the inlet only states ordinary genericity

The stronger genericity used by strict-sign tapes can be arranged without changing **any** actual payer book. For a current row $d$, replace $Q_d$ in Lemma E by the maximum value of all pairs cold at that row (not merely the globally absent pairs). Choose the new marker strictly between $\max(\eta_d,Q_d)$ and its current marker, avoiding all differences of values of two ordinary subsets. Every previously paid pair remains paid, and every previously cold pair stays cold. Lemma C preserves badness.

Do this for the four rows in order, using the genuine attained-source theorem at each current bad profile. The ordinary data stay positive and subset-generic throughout, which is the theorem's ordinary-data hypothesis. Each new marker avoids every possible tie between a subset containing $h$ and one not containing $h$; later changes of other rows do not affect this row's comparisons. Thus the final marked profile is fully subset-generic with exactly the original four payer books and physical graph. Its genuine sources are selected afresh; no old cross-row custody is asserted. This gives a same-leaf reduction whenever full marked genericity was not already part of the selected inlet.

## F. Elementary source-frame restrictions

Let a true one-free designated source be
$$
d:R,\qquad c:P,\qquad e:T,\qquad b:\{h\},
$$
with free ordinary good $x$, $v_d(R)=\eta_d<f_d$, $\eta_d$ strictly above each ordinary singleton, and $P,T$ funded for their actual owners. Put $S=R\cup\{x\}$.

All three ordinary rooms have at least two goods. Their sizes sum to eight. Therefore the possible widths of $(S,P,T)$, up to interchanging the two actual continuing roles, are
$$
(3,2,4),\quad (3,3,3),\quad (4,2,3),\quad (5,2,2).
$$

There is no $d$-paid pair in $S$: replacing $R$ by such a pair improves $d$, preserves its old outgoing comparisons and exposes only singleton heads to all other funded observers, giving four-funded EFX. Nor is there a pair in $S$ paid by the actual bare holder $b$: give that pair to $b$, bare $h$ to $d$, and retain both funded continuing rooms. Both changed owners buy the retained heads from their old receipt floors, and all new ordinary heads are singletons.

Every pair inside a continuing room of width at least three is $d$-cold: it is contained in an actual deletion head of that room, already bought by $R$, so it costs at most $\eta_d<f_d$.

If $S$ has width three and all its pairs are globally cold, appending $x$ completes literal EFX. The designated row improves; each other receipt is funded and buys every new pair head. There is no requirement that the appended room funds $d$.

If $S$ has width three, or width four and all its pairs are globally cold, each physical deletion $S\setminus\{y\}$ is an eligible replacement for $R$ whenever it improves $d$. Thus every such head costs at most $\eta_d$; in the generic positive source, the real free good is the least $d$-valued member of $S$. These are the local source licences used by the triangle-free chart enumerators.
