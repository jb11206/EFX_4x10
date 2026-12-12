# Worksheet 50: actual-source lemmas and all-head checks

This file supplies the detailed source licences used in [the proof](PROOF-READING.md). All goods and owners below are physical. We use the standing positive additive common-favourite bad profile, with $f_i=v_i(h)$, no complete literal EFX and no four-funded literal EFX partial. A head always deletes one actual good.

The genuine attained-$\eta$ interface is imported from the shared input, [the same-marker designated-source result](../../../frontier-package/designated-eta-complete/README.md). We derive the needed safe-lowering interval below from its full eligible maximum. The elementary consequences proved here do not add source assumptions. In particular they do not identify $\Gamma^-$ with $\eta^+$.

## Source Lemma 0. Generic marker selection without losing any actual payer

Fix the ordinary prices and suppose the actual marker vector $f$ is bad. For each complete physical owner map, the set of marker vectors at which it is EFX is an intersection of finitely many weak linear inequalities, hence closed. For each partial physical owner map, the set where it is EFX and four-funded is likewise closed. There are finitely many such maps. Therefore the union of all successful complete or four-funded possibilities is closed, and its complement, badness, is open.

Choose a sufficiently small open product box around $f$ contained in that bad set. For each row choose $f_i'<f_i$ in its coordinate interval, strictly above every originally personally cold pair price and every ordinary singleton, and avoid every finite ordinary subset-sum or subset-difference value that would cause an unwanted marker tie. This is possible: every originally cold pair and every singleton has strictly positive slack below $f_i$, and there are finitely many of them. An open interval remains after imposing those lower bounds and removing finitely many points. The independent coordinate choices give a vector inside the same bad product box.

Every originally weakly paid pair remains paid, now strictly; every originally cold pair stays cold. Thus the graph, **each row's payer flags**, activity and physical shape are unchanged. Positivity and ordinary subset-genericity are unchanged, and $h$ remains a strict favourite. The resulting profile is genuinely bad by the chosen neighbourhood. Apply the actual designated-source theorem afresh there. No equality of old and new attained maxima, no common continuing owner and no transport of an old source is asserted.

Sections 2–5 of the proof already work at the original weakly funded marker. This optional preliminary selection is used only if an imported numerical convention needs strict generic markers. It introduces no assumption on the original upper marker.

## Source Lemma 1. Repair of internally EFX funded stock

Suppose three distinct agents own three pairwise disjoint ordinary packets, each funded at its actual owner, and all three owners buy every literal head of the other two packets. Give bare $h$ to the fourth agent.

If the bare holder buys all ordinary heads, this is already a four-funded literal EFX partial. Otherwise let the bare holder take a most expensive literal head among all three ordinary packets in its own row, and give bare $h$ to that packet's former owner. Release the one deleted good.

The incoming ordinary owner strictly exceeds its marker, because some head was unaffordable from $h$, and its chosen head is maximum. It buys every head of the other two packets. Each continuing owner buys the new packet even whole: it was a literal head of the previous rival packet. Thus the three ordinary packets remain internally literal EFX and funded. The new bare holder is funded too.

Each exchange reduces the total number of allocated ordinary goods by one. Hence the process terminates, and termination yields a four-funded literal EFX partial. Under the badness assumption, **no such internally EFX three-funded ordinary stock can exist**.

There is a useful improvement version. Suppose one ordinary owner is the nominated row $W$, holding a packet $Z$ with $v_W(Z)>\eta_W$, and the other two ordinary owners are funded. Suppose again that the three ordinary packets are internally EFX. Perform the same repair. If $W$ is ever displaced to $h$, all four agents thereafter remain funded and the preceding argument contradicts badness. If $W$ is never displaced, it retains $Z$; termination gives either four funds or an eligible $W$-improvement above the full maximum $\eta_W$. Both are impossible.

This improvement version permits any number of unallocated goods. It therefore licenses genuine stock-improvement words without pretending that the comparison allocation is one-free.

## Source Lemma 2. Finite refinement of the attained source

Fix one actual nominated row $W$, and one physical packet $R$ of value $\eta_W$ from an attained one-free source. Among all attained one-free sources with this same $W:R$, maximize the sum of the other agents' own receipt values.

This is a nonempty finite set of physical allocations, so a maximum exists. The row owning bare $h$, both continuing owners, both ordinary continuing packets and the unique free good are the ones in this **single chosen source**. Any further tie can be resolved by a fixed order.

Whenever a proposed exchange keeps $W:R$ fixed, remains one-free and literally EFX, keeps the two ordinary continuers funded, and strictly increases the sum of the other three agents' own receipts, it contradicts this secondary choice. In particular, if the bare holder stays fixed, an increase of the two ordinary continuing receipts suffices. Replacing one continuer's good by the free good must be checked against every rival head before using this principle. The secondary maximum supplies no unconditional spare-rank inequality.

No physical owner from a different independently selected source is identified with an owner in this one.

## Source Lemma 3. A tested marker preserves the actual payer flags and source

### The legal one-coordinate interval

First, suppose only $v_W(h)$ is lowered from $f_W$ to $t$, where $\eta_W<t\le f_W$, with the other prices fixed. We prove that badness persists. Assume instead that a complete EFX allocation or a four-funded EFX partial appears at the changed prices, and inspect the location of $h$.

- If $W$ owns $h$, restoring its old value only increases $W$'s receipt; its rivals are ordinary and unchanged. All other rows' prices are unchanged. The successful allocation already restores to an original successful allocation.
- If $h$ is bare at a different row, all literal EFX tests are unchanged on restoration. A complete allocation directly contradicts old badness. In a four-funded partial, $W$'s ordinary receipt is at least $t>\eta_W$; on restoration either it is still funded, or it is a genuine eligible improvement with the other two ordinary owners funded and $h$ bare. Both are impossible.
- If $h$ is mounted at a different row, deleting one physical companion exposes $h$. Thus the three outside owners are funded at the changed markers, and $W$'s ordinary receipt exceeds $\eta_W$. Give the mounted owner bare $h$, release its companions, and restore the old marker. The three ordinary rooms are internally EFX: all ordinary values are unchanged. The two non-$W$ ordinary owners are actually funded at the old markers, and $W$ has the strict $\eta_W$-improvement. Lemma 1's improvement repair contradicts old badness or maximality.
- If $h$ is unallocated, the new successful map is necessarily a four-funded partial. Vacate any non-$W$ row's ordinary room and give that row bare $h$. Restore the old marker and apply the same improvement repair to the remaining three ordinary rooms.

These four cases exhaust the physical location of $h$, and establish the legal interval. This is also the [written one-coordinate restoration proof](../../../analytical-continuation/eta-relowering-physical-pair-stability.md#legality-of-one-coordinate-relowering); it uses the full eligible maximum, not a padded-room funding sign.

### Choosing the finite tested representative

Fix $W$ at the actual source. Let
$$
 {\cal C}_W=\{P\subset I:|P|=2,\ v_W(P)<f_W\}
$$
be **all personally cold pairs**, including pairs that some other row funds. Set
$$
 \tau=\max\bigl(\{\eta_W\}\cup\{v_W(P):P\in{\cal C}_W\}\bigr).
$$
This is a finite maximum strictly below $f_W$.

Choose $f'_W$ strictly between $\tau$ and $f_W$, below every ordinary subset value that is strictly above $\tau$, and away from the finitely many genericity boundaries. Such a choice exists: among the finite relevant ordinary values above $\tau$, take their minimum, if any, and choose inside the resulting nonempty right interval. Leave every ordinary price and every other row's marker fixed.

By the legal interval just proved, badness persists, because $f'_W>\eta_W$. Since $\eta_W$ exceeds every $W$-ordinary singleton, $h$ remains a strict favourite in row $W$.

All individual pair flags persist. Every old paid pair remains paid on lowering the marker. Every old $W$-cold pair is at most $\tau<f'_W$, so none becomes paid. The other rows are unchanged. Thus the full labelled payer book, aggregate graph, activity count and support-based nominated role are unchanged.

The **entire eligible $W$-family** is also unchanged. In an eligible allocation $h$ is bare at another row. All its heads are empty. Changing only $v_W(h)$ changes no literal EFX test in such a physical allocation, no other row's funding, and no ordinary packet's value. An old eligible $W$-receipt is at most $\eta_W<f'_W$, so remains deficient. Conversely any newly eligible deficient receipt is below $f'_W<f_W$ and already satisfied the same EFX and funding tests before lowering; it was old-eligible. Therefore the two eligible families coincide. The attained maximum, physical packet $R$, whole one-free source and fixed-$R$ secondary maximum from Lemma 2 survive unchanged.

For every ordinary subset $Z$, this choice gives the finite disjunction
$$
 v_W(Z)\ge f'_W
 \quad\text{or}\quad
 v_W(Z)\le\eta_W
 \quad\text{or}\quad
 v_W(Z)\le v_W(P)\ \text{for some }P\in{\cal C}_W.
$$
Indeed if $v_W(Z)>\tau$, the first alternative holds by choice of $f'_W$; otherwise the maximum defining $\tau$ witnesses one of the other alternatives.

This is the numerical source clause used by the archives. It holds at the **legally chosen representative**, not at an arbitrary initial upper marker. Any contradiction at the representative contradicts the existence of the starting bad profile. No completed allocation needs to be transported backwards through a price change.

The explicit archived proof is in the balanced-(3,3) package's sources/tested-marker.md, with the finite refinement in sources/continuing-receipts.md; the other packages repeat the same licence. See the pinned archive records in [the graph record](VERIFICATION-READING.md).

## Source Lemma 4. A genuinely cofunded old pair forces the other continuer's veto and the native domains

This lemma fills out an often abbreviated shared-bank source filter. It is proved specifically under the triangle-free hypothesis of Worksheet 50.

Let the chosen source be
$$
 W:R,\quad i:p,\quad k:T,\quad B:\{h\},\quad\text{free }z,
$$
where $p$ is a physical pair actually funded by $i$, and suppose it is also actually funded by a row $j\in\{W,B\}$. Let $r$ be the remaining row outside $\{i,j,k\}$. Put
$$
 S=R\cup\{z\},\qquad V=I\setminus p.
$$
Then:

1. $k$ strictly rejects some literal head of $S$ from its old receipt $T$.
2. Every row other than $k$ has its ordinary favourite in $p$.

### Step 1: actual pair and singleton consequences

The individual-star argument in Section 2 of the proof shows that neither $i$ nor $j$ can pay a pair in $V$: such a pair would be disjoint from their paid $p$. Also each of their maximum ordinary goods lies in $p$. Indeed, an outside maximum together with the paid pair would create a paid triangle. Genericity makes the ordinary favourite unique, although the relevant price inequalities do not need that uniqueness.

### Step 2: a minimum desired proper subset of the enlarged deficient room

Appending $z$ to $W:R$ assigns all ten goods. If it were EFX it would be a forbidden complete allocation. Since only $W$'s packet grows, a failed test is a literal head of $S$ strictly exceeding some observer's old receipt.

Among all subsets of $S$ strictly exceeding **some** row's old receipt, choose $X$ with minimum cardinality. An offending proper head qualified, so $X\subsetneq S$. By minimality, every head of $X$ is bought at every row's old receipt.

No row other than $k$ can be a claimant:

- If $W$ claims $X$, replace $R$ by $X$, retaining the other three packets. The new heads are bought at all old rival receipts and $W$ improves against unchanged rivals. This is an eligible improvement or a four-funded partial.
- If $B$ claims $X$, give $X$ to $B$, bare $h$ to $W$, and retain $i:p,k:T$. Every recipient is funded. All heads of $X$ are bounded by old receipts; $W$'s new receipt exceeds its old one; $B$ improves on its old marker and buys all old rival heads.
- If $i$ claims $X$, give $X$ to $i$, $p$ to its other actual sponsor $j$, $h$ to $r$, and retain $k:T$. Row $i$ improves; row $j$'s paid pair reaches its marker and therefore weakly exceeds its old receipt (which was $\eta_W$ or its bare marker). Row $r$'s marker weakly exceeds its old receipt. Each new $X$-head is below every old receipt; every $p$-head is a singleton; each unchanged $T$-head was already bought before the changes. Thus this is also a four-funded literal EFX partial.

All cases contradict badness or maximality. Therefore $k$ claims $X$, so
$$
 v_k(X)>v_k(T)\ge f_k.
$$
Since $X$ is proper in $S$, some literal $S$-head contains it, proving assertion 1.

The disjoint funded packets $T,X$ lie in $V$. Because the original source is one-free and $|p|=2$,
$$
 |R|+|T|=6,\qquad |X|\le|R|,\qquad |X|+|T|\le6.
$$

### Step 3: a funded scalar EFX cut of the seven-good complement

Pad $T,X$ to a partition of all seven goods $V$. Both resulting sides are funded in row $k$. Among all partitions of $V$, choose one maximizing the smaller $k$-value; call the sides $A,D$. Both are still funded.

This scalar cut is EFX for $k$. The only possible failure would be a cheaper side $D$ and an atom $a\in A$ with
$$
 v_k(D)<v_k(A\setminus\{a\}).
$$
Moving the positive atom $a$ to $D$ makes both new side values strictly exceed the previous smaller value, contradicting its maximality.

### Step 4: both true sponsors of $p$ guard every cut head from their markers

Suppose one of $i,j$ rejects a cut head, say $H=A\setminus\{a\}$. Among all subsets of $H$ funded by either $i$ **or** $j$, choose one $Y$ of minimum cardinality, and give it to an actual payer $s\in\{i,j\}$. Let $t$ be the other payer.

No pair in $V$ is paid by either sponsor, so $|Y|\ge3$, whence $|A|\ge4$ and $|D|\le3$. Consider the three ordinary packets
$$
 s:Y,\quad t:p,\quad k:D.
$$
They are disjoint and funded. Every internal EFX direction is justified:

- Every head of $D$ has at most two goods, all in $V$, so both $s$ and $t$ buy it from their marker floors.
- Every head of $Y$ is below both sponsor markers by the minimum-cardinality choice across **both** sponsors. In particular $t:p$ buys it.
- Scalar EFX gives $v_k(D)\ge v_k(H)\ge v_k(Y)$, so $k:D$ buys $Y$ even whole.
- Every head of $p$ is an ordinary singleton, bought by the funded $s$ and $k$.
- The $Y$-holder already buys $D$'s heads by the first point.

Thus this is internally literal-EFX three-funded ordinary stock. Lemma 1 turns it into a forbidden four-funded partial. Consequently neither sponsor rejects any head of either scalar side.

The width bound $|D|\le3$ is essential here. One cannot simply assert that the other full side is guarded while allowing both sponsors to reject its multigood heads.

### Step 5: the fourth ordinary favourite is forced into the pair

Suppose $r$'s ordinary favourite $c$ lies in $V$. Let $r$ choose its preferred whole scalar side $F\in\{A,D\}$, and give the other side $G$ to $k$. Allocate
$$
 r:F,\quad k:G,\quad i:p,\quad j:\{h\}.
$$
This uses all ten goods.

Row $r$ buys $G$ even whole. Its chosen side costs at least the side containing $c$, hence at least $v_r(c)$, which buys each singleton of $p$. Row $k$ buys the heads of $F$ by scalar EFX and the singleton heads of $p$ from its funded floor. Rows $i,j$ buy every side head from their markers by Step 4; their actual receipts are at least those markers. Heads of bare $h$ are empty. Therefore this is a complete literal EFX allocation, a contradiction.

So $r$'s favourite lies in $p$. Together with Step 1, all rows except $k$ have their ordinary favourite in $p$, proving assertion 2.

This proves the exact native-domain and other-continuer-veto restrictions used in the source catalogues. At no point is a bare holder moved onto its own old wide room without checking that room's literal heads.

## Source Lemma 5. Actual funded-bank cap and the head-guard insertion interface

The existing hand limbs sometimes use a real four-good set $M\subset I$ with this property: after omitting any specified agent, the four goods can be partitioned into two physical pairs assigned to two distinct true payers among the other three agents. The matching and payers may depend on the omitted agent. Let $U=I\setminus M$, so $|U|=5$.

Every row prices $U$ strictly below its own marker. Otherwise choose, over all rows and all funded subsets of $U$, one of minimum cardinality. Every head of that subset is below every row's marker by minimality. Assign the subset to an actual payer, the two real pairs covering $M$ to two surviving keepers avoiding that payer, and bare $h$ to the fourth row. Its literal heads are respectively cold subsets, singletons and the empty set, so it is a forbidden four-funded partial.

In fact every row $i$ satisfies
$$
 v_i(U)<\max_{x\in M}v_i(x).
$$
If not, assign $U$ to $i$, use its two surviving pair keepers on $M$, and give bare $h$ to the fourth row. All heads of $U$ are cold at every observer by the whole-$U$ cap; $i$ buys all four singleton pair heads by the supposed inequality. This would be complete literal EFX.

The same cap argument permits the mosaic induction used in some archives. For a proposed four-set $M$, suppose for each actual row either its cap $v_i(I\setminus M)<\max_{g\in M}v_i(g)$ has already been proved, or there are two real covering pair keepers after omitting that row. The minimum-cardinality funded-subset argument above still applies: its issuer cannot be a pre-capped row, so the required two keepers exist. Once the whole complement is below every marker, the same complete-allocation argument proves every remaining row's cap.

A known row cap for a four-set $Q$ can supply the cap for $M$. It suffices to inject the equally sized difference $Q\setminus M$ into $M\setminus Q$, with every target at least as dear as its source in that row. Additivity then gives
$$
 v_i(I\setminus M)\le v_i(I\setminus Q)
 <\max_{g\in Q}v_i(g)\le\max_{g\in M}v_i(g).
$$
Use only donors from strictly earlier proved layers. Base layers are the robust four-sets with a genuine matching after every omission. All ordinal comparisons used by a structural witness follow from actual paid/cold pairs sharing a common atom, or their transitive consequences: $v_i(m+t)\ge f_i>v_i(n+t)$ implies $v_i(m)>v_i(n)$. Thus neither the cap induction nor its rank witnesses are circular.

Here is the precise rank-freeze interface invoked by the archived hand and mosaic witnesses. It requires only that $M$ be capped at every row, whether proved by the robust argument or the preceding induction. Choose an actually funded pair $P\subset M$ at a real row $F$, and write $M\setminus P=\{x,y\}$. Give distinct incumbent rows $X,Y$, both different from $F$, two disjoint physical seed packets in $I\setminus P$. Require the two seeds to be mutually literal EFX, and each incumbent's own seed value to buy **both** atoms of $P$. The seeds may be multigood; separate singleton seeds $x,y$ are one special case. Let the fourth row be the entrant. Suppose also that
$$
 v_F(P)\ge v_F((U\cup\{x\})\setminus\{g\})
 \quad(g\in U\cup\{x\}),
$$
and the same inequalities hold with $y$ in place of $x$.

Use [two-agent completion retaining both receipts](../../../analytical-continuation/common-favorite-top-three.md) to extend those two mutually EFX seed packets to EFX on $U\cup\{x,y\}$ at the incumbents, preserving their respective seed floors. Then [capped three-agent eight-good insertion](../../../analytical-continuation/three-agents-eight-goods-with-capped-initial-receipts.md) inserts the entrant and $h$. It gives the entrant its marker floor, and each incumbent at least the minimum of its old receipt and its marker. Both quantities buy both atoms of $P$, so all three rows pay the eventual frozen pair's heads.

If $h$ is bare, the two ordinary rooms separate $x,y$. Indeed neither can be wholly in $U$: the entrant has a marker floor. An incumbent wholly in $U$ would face a room containing both marks. Deleting $x$ and deleting $y$ in its two EFX tests shows that its own receipt buys each of $x,y$. Its retained capped floor already buys both atoms of $P$. Thus its receipt buys every atom of $M$, contradicting that it is at most $v_i(U)<\max_{g\in M}v_i(g)$. This argument applies to the multigood mosaic seeds as well as singleton seeds.

If $h$ is mounted with a companion, both $h$-free neighbours are funded: deleting an actual companion exposes $h$. They too must each contain a mark, since $U$ is globally below the markers. Therefore the two $h$-free ordinary rooms are subsets of $U\cup\{x\}$ and $U\cup\{y\}$, respectively. In the bare case the same conclusion holds for its two ordinary rooms.

The displayed inequalities let $F:P$ buy every head of these two rooms: deleting an actual good leaves a subset of the corresponding tested six-set head. In the bare case adjoining $F:P$ gives complete EFX. In the mounted case, retain only $F:P$ and the two $h$-free funded neighbours. These are internally EFX funded ordinary stock, so Lemma 1 finishes.

This is the exact capped-insertion/head-guard argument checked by the relevant original-price hand witnesses. The standard two-agent retaining result needs positive values, as supplied here. The capped theorem allows nonnegative values and counts physical deletions. No unrestricted four-agent existence theorem is used.

## Dependency boundary

The finite graph exclusions also contain explicit case-specific quiet-reserve recuts and genuine secondary-source exchanges. Their unchanged hypotheses and physical words were inspected in the component audits; their support, role and exact numerical joins were replayed. Those are imported results, identified by immutable archive hashes in [the graph record](VERIFICATION-READING.md). This file proves the shared entrance licences rather than asserting that numerical replay alone proves a geometric source theorem.

The programme-level shared inputs are the genuine attained-source result and the already proved two-/three-agent results just cited. Safe lowering has been derived from the full attained maximum above. Applying these results here addresses only the eleven physical shapes of Worksheet 50.
