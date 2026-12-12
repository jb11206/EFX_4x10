# W3. Physical omission thresholds, attained one-free sources, and price transport

**Inlet and conclusion.** Four labelled agents have finite nonnegative additive valuations on ten distinct physical goods with a common weak favourite $h$. Assume no complete literal EFX allocation and no partial literal EFX allocation funding all four at their own values of $h$. A partial owner map allows goods to be unassigned, and EFX tests deletion of every physically present rival good; its value may be zero. Write $H_i(V)=\max(\{0\}\cup\{v_i(V\setminus\{g\}):g\in V\})$. We construct a single positive subset-generic bad upper marker, with independent actual one-free maximisers for all four nominees at precisely that marker. No four-agent complete-existence theorem, graph leaf or assumed source is an input. We use the public additive three-agent complete EFX theorem and only the **weak complete-or-four-funded** alternative for three fans of $h$ and one fan of another good. Its [separate proof is supplied here](MIXED-ALTERNATIVE.md). The only public existence inputs are [Chaudhury, Garg and Mehlhorn](#three-additive-agents) and, through that alternative, [Akrami et al., Theorem 1](#one-additive-agent-and-two-monotone-agents).

**Original strict refinement.** Promote $h$ by a positive $\epsilon$ in every row, smaller than every nonzero original strict subset-sum gap (if there is none, use any positive $\epsilon$). This preserves every originally strict subset comparison, while $h$ becomes a strict common favourite. Number the ten goods injectively $j=0,\ldots,9$, and add $\delta 2^j$ to each atomic value, choosing $\delta>0$ so small that $1023\delta$ is smaller than every positive gap after promotion. Each singleton is positive and every pre-existing strict comparison persists. Distinct subsets formerly tied are separated by their binary sums. Each fixed complete owner map had a strictly failed EFX inequality; each partial owner map had either such a failure or a strictly failed funding test against $h$. All those failures at the original profile remain at these new prices. This refinement, but not every later marker replacement, preserves all original strict comparisons.

Work at a hypothetical strictly positive counterexample with distinct subset sums in each row and common favourite $h$. Put $I=G\setminus\{h\}$, keep the ordinary values $w_i(g)=p_i(g)$ for $g\in I$ fixed, and write $t_i=p_i(h)$. A **marker** $b=(b_i)_{i\in A}$ sets the price of $h$ to $b_i$ at agent $i$ and changes nothing else. It is bad if neither a complete EFX allocation nor a four-funded partial exists at these prices. Below $H_i$ of an ordinary bundle is computed from $w_i$.

## Repair when the favourite is held alone

Suppose three agents hold ordinary bundles which are EFX among themselves and the omitted agent $r$ holds $\{h\}$. If $r$ envies some ordinary bundle even after one deletion, choose a one-good deletion $C=X_j\setminus\{g\}$ with greatest value to $r$ among all ordinary deletions. Give $C$ to $r$, give $\{h\}$ to $j$, and release $g$. Agent $r$ pays every remaining ordinary deletion by the choice of $C$, and is funded since $w_r(C)>b_r$. Each continuing ordinary owner already paid $C$ as a deletion of $X_j$, so pays every deletion of $C$ by nonnegativity. The new holder of $\{h\}$ is funded at equality. Thus ordinary internal EFX and the funding of each previously funded agent are preserved. Each exchange releases an ordinary good. After finitely many exchanges the bare holder pays all ordinary deletions, and the partial allocation is EFX.

Call three internally EFX ordinary bundles *stock at $b$* if their three distinct owners are funded at their respective $b_i$. Giving the omitted agent $\{h\}$ and applying repair shows that stock yields a four-funded EFX partial. Conversely, from such a partial discard the bundle containing $h$, or discard any one bundle if $h$ is free. The other three form stock. A complete EFX allocation in which $h$ has a companion also yields stock: deleting a companion leaves $h$ in the rival bundle, so each ordinary owner receives at least their own value of $h$.

## The omission thresholds

An ordinary cut omitting $i$ divides all nine ordinary goods among the other three agents so that they are EFX among themselves. At least one such cut exists by the [three-agent additive theorem](#three-additive-agents). Define the attained finite minimum
$$
\Gamma_i=\min_{Y\text{ an ordinary cut omitting }i}\ \max_{j\ne i}H_i(Y_j).
$$
We have $t_i<\Gamma_i$: otherwise give $i$ the bare favourite and use a minimising cut. This is complete EFX, contrary to the initial hypothesis. There is no stock at $\Gamma$, since it would be stock at the smaller floors $t$ and would yield a four-funded partial there.

Let $\mathcal P_i=\{w_i(S):S\subseteq I\}$ and $\mathcal D_i=\{w_i(T)-w_i(S):S,T\subseteq I\}$. Take $L_i$ to be the maximum of $t_i$ and all elements of $\mathcal P_i\cup\mathcal D_i$ strictly below $\Gamma_i$. Choose $f_i=(L_i+\Gamma_i)/2$. For ordinary $S$,
$$
w_i(S)\ge f_i\quad\Longleftrightarrow\quad w_i(S)\ge\Gamma_i.
$$
Also $f_i\notin\mathcal D_i$, so no new subset-sum tie arises between a bundle containing $h$ and an ordinary bundle. If both bundles contain $h$ its value cancels. The marked profile is therefore positive and subset-generic, with strict common favourite $h$.

The equivalence rules out stock at $f$, hence also a four-funded partial and a complete allocation with a companion to $h$. A complete allocation with $h$ alone at $i$ would give an ordinary cut with maximum deletion at most $f_i<\Gamma_i$, impossible. This proves badness of the selected vector without assuming that edge sets at $t$ and $f$ agree.

# An attained maximum and the last spare good

Fix a nominee $a$. An allocation is **eligible at $f$** if it is partial EFX, $h\notin X_a$, and all agents other than $a$ are funded. Write $m_a=\max_{g\in I}w_a(g)$. For $0\le x\le f_a$ let $f[x]$ denote the profile that changes only $a$'s price of $h$ to $x$. In this notation funding at the changed profile means reaching the actual changed price of $h$, even when $h$ is not a favourite for $a$.

**Transport back to $f$.** Suppose at $f[x]$ there exists a complete EFX allocation or an EFX partial funding all four. Then there is an eligible allocation at $f$ giving $a$ at least $x$.

* If $a$ owns $h$, raising its price preserves every EFX comparison: $a$'s own utility increases and other agents' prices do not change. In the funded case its own funding floor and its utility increase by the same amount. Either exit would contradict badness at $f$.
* If $h$ is held alone by $b\ne a$, the only head of that rival bundle is empty. A complete exit would remain complete EFX at $f$, impossible. A funded partial retains all its comparisons and all non-nominee funding on restoration. Agent $a$ keeps its ordinary bundle of value at least $x$.
* If some $b\ne a$ holds $h$ with a companion, all three ordinary owners reach their respective changed prices of $h$. For a funded partial this is explicit; for a complete EFX allocation delete a companion, leaving $h$ in the head. Strip $b$'s bundle to $\{h\}$ and restore $f$. The three ordinary bundles are still internally EFX; their two owners other than $a$ remain funded.
* If $h$ is free, only a funded partial is possible. Choose $b\ne a$ and replace its bundle by $\{h\}$, releasing its previous goods. Restore $f$. Again the three ordinary bundles are internally EFX, the other two ordinary owners are funded and $a$ holds at least $x$.

In the last two cases apply bare-holder repair at $f$. Were $a$ ever displaced to $\{h\}$, all four agents would then be funded: the outgoing bare holder takes a head strictly above its floor, the other two agents retain their funding, and $a$ is funded at equality. Funding would persist through the remaining exchanges to a four-funded EFX partial at $f$, impossible. Thus $a$ retains the original ordinary bundle throughout. This proves the transport assertion. It does not assert that an arbitrary original allocation stays EFX after a price change.

**Obtaining the seed from the weaker mixed alternative.** At $x=m_a$ choose a maximising ordinary singleton $p$ for $a$. The other three agents designate $h$ and $a$ can designate $p\ne h$, even though $p$ and $h$ tie. Apply only the weak three-plus-one **complete-or-four-funded** alternative at these actual prices. Its funding floors agree with the four current marker prices: for the nominee, $v_a(p)=v_a(h)=m_a$; for each other agent, $h$ is a favourite. Both conclusions are inputs to the transport just proved. Hence there is an eligible map at the original $f$ with $w_a(X_a)\ge m_a$. The seed does not use the theorem that a partial funded at a mixed profile can be completed, any of the mixed-price terminal triangles, or the four-agent ten-good theorem being proved.

**Maximisation.** There are finitely many partial owner maps, so $\eta_a=\max w_a(X_a)$ over eligible maps is attained. It is below $f_a$, since otherwise all four would be funded. In an eligible map $h$ cannot be mounted at a rival: deleting its companion would fund $a$. If $h$ were free the other three bundles would give stock, also impossible. Thus $h$ is held alone by some $r\ne a$. At least one ordinary good is free. If $\eta_a=m_a$, ordinary subset-genericity forces the maximising bundle to be the singleton of value $m_a$. Append a free good to it. The other agents pay each actual singleton deletion of the new pair because they are funded above all their ordinary singleton values. The change strictly improves $a$, a contradiction. Hence $m_a<\eta_a<f_a$.

Among the maximisers, maximise the sum of own utilities. A Pareto improvement through an EFX partial would preserve the other agents' funding and cannot fund $a$ or give $h$ to $a$ without funding all four. It remains eligible, keeps $a$ at $\eta_a$, and strictly increases the sum. The chosen allocation therefore admits no such improvement. Every ordinary owner has at least two goods and every agent's utility $U_i$ exceeds every ordinary singleton value in their row.

## Fewer free goods than sources

Call an owner $j$ a source if $v_i(X_j)\le U_i$ for all $i$. Call a bundle safe if each of its one-good deletions is worth at most $U_i$ to every $i$. Existing bundles are safe by EFX and nonnegativity, including for their own owners. A safe subset of an owner's own bundle plus free goods cannot strictly improve that owner; unilateral replacement would be an EFX Pareto improvement.

Suppose there were at least one free good per source. Assign a distinct free good $g_j$ to each source $j$. Within $X_j\cup\{g_j\}$ choose an inclusion-minimal bundle $K_j$ strictly desired by some agent. Such a bundle exists by positivity, and is safe by minimality. It must contain $g_j$ because nobody strictly desires $X_j$; a witness $c_j$ who strictly desires $K_j$ cannot be $j$ by the preceding observation. For a nonsource $j$, take $K_j=X_j$ and let $c_j\ne j$ strictly desire it. The map $j\mapsto c_j$ on four agents has a cycle and no fixed point. Give each $K_j$ on the cycle to its witness and make no change off the cycle. Bundles are disjoint by the distinct spare assignment; each is safe at the old utilities and each participant strictly gains. This contradicts terminality.

The bare holder $r$ is not a source, since $a$ strictly envies $\{h\}$. Thus there are at most three sources and at most two free goods.

## Excluding exactly two free goods

Suppose the two spares are $g,z$, ordered so that $w_r(g)\le w_r(z)$. All three ordinary owners must be sources. Seven assigned ordinary goods in three bundles of size at least two give sizes $2,2,3$.

For each ordinary owner $j$, $X_j\cup\{g\}$ strictly improves $j$ but cannot be safe. A proper deletion is strictly desired. Inside that deletion choose an inclusion-minimal bundle strictly desired by some agent $c_j$. It is safe; it contains $g$ since $j$ is a source; it is not $\{g\}$ by the singleton bounds. Write it $T_j\cup\{g\}$ and set $L_j=X_j\setminus T_j$. Both parts are nonempty because the chosen bundle lies inside a proper deletion. The witness $c_j$ differs from $j$. The offer cannot improve $j$, hence $w_j(L_j)\ge w_j(g)$.

Set $c_r=a$. Take a cycle of $j\mapsto c_j$. Write $d(i)$ for the predecessor of $i$ on the cycle, so $i$ strictly desires the offer from $d(i)$ (the whole $\{h\}$ if $d(i)=r$). Among the six nonempty pieces $T_j,L_j$ only one can have size greater than one: together they contain seven goods. A cycle recipient $i$ with $i,d(i)\ne r$ is called wide if $L_i$ or $T_{d(i)}$ has size greater than one. There is at most one such recipient, since each piece has at most one destination.

Keep the bundles off the cycle and redistribute on it as follows:

* If $d(i)=r$, give $i$ the whole $\{h\}$.
* If $i,d(i)\ne r$ and $i$ is not wide, give $i$ the pair $L_i\cup T_{d(i)}$.
* Give a wide recipient the exact offer $T_{d(i)}\cup\{g\}$.
* If $r$ is on the cycle, give it $T_{d(r)}$ with $g$ if nobody is wide and with $z$ otherwise.

No piece is assigned twice, and at most one recipient uses each spare. A recipient keeping $L_i$ does at least as well as with the strictly preferred offer, since $w_i(L_i)\ge w_i(g)$. The bare holder likewise gains if it substitutes $z$ for $g$. All other participants receive their preferred offers exactly. The new bundles are old-safe: ordinary nonwide pairs expose only singletons; exact offers are safe by construction. If $r$ receives $z$, the unique wide piece occurs elsewhere, so $T_{d(r)}$ is a singleton and this last bundle also exposes only singletons. Old bundles and $\{h\}$ cause no new comparisons. The resulting EFX Pareto improvement is impossible. There is consequently exactly one free ordinary good. Each nomination has its own witness; no owners or spares have been identified across nominations.

## The exact one-coordinate slice

For every $0\le x\le f_a$,
$$
\text{a complete EFX allocation exists at }f[x]
\quad\Longleftrightarrow\quad x\le\eta_a.
$$
If $x\le\eta_a$, take the selected maximiser at $f$. Agent $a$ sees bare $h$ at another agent, so lowering its price there cannot change any old deletion comparison. The other three agents are still funded and $a$ now also meets the changed price of $h$. Append the unique free ordinary good $z$ to the bare holder. The only newly exposed heads are $\{h\}$ and $\{z\}$. Every ordinary owner pays the first by funding and the second by the strict singleton bounds; the old bare holder strictly gains. This gives a complete allocation. Conversely, at $\eta_a<x\le f_a$, either a complete EFX allocation or a four-funded EFX partial at $f[x]$ would, by transport, give an eligible receipt of at least $x$ at $f$, contradicting maximality. Here $x>\eta_a>m_a$, so the same $h$ is still a strict common favourite. This is a coordinate slice with the other three prices fixed, *not* licence to lower all four coordinates simultaneously.

A distinct lower-gap normalisation can nevertheless be justified one coordinate at a time. First note that between bad valid vectors $b'\le b$ the maximum of any nominee cannot decrease: take its old one-free maximiser at $b$. The two continuing ordinary owners still meet their own floors at $b'$, and ordinary comparisons are unchanged. Repair any objections of the bare holder at $b'$; displacement of the nominee would yield four funded agents, impossible. The result retains its old receipt, hence the new maximum is at least as high; it is not necessarily the same one-free witness. Now process the four rows in fixed order. Lower the current row's marker to a value strictly between its current attained maximum and the first larger ordinary subset sum or its old marker, whichever comes first (use the old marker if no larger ordinary sum exists). Avoid its finite set of tie-producing differences. The exact slice gives badness for the new vector, and the preceding argument gives monotonicity of the maxima. Once processed, that row's maximum cannot increase either: it is an attained ordinary sum below its own fixed marker with no larger ordinary sum in between. Reapply the source argument at each bad valid vector as needed. The resulting lower last-gap profile is not the original upper last-gap profile. Ordinary funded pairs can be added on lowering; old pair counts, payers and source labels cannot simply be reused.



## Exactly what the later graph split receives

For each **actual** nominated row W there are distinct rows J,K,B, disjoint ordinary rooms U,P,Q and one ordinary spare z, with the nine ordinary items partitioned as U,P,Q,{z}. The actual allocation W:U, J:P, K:Q, B:{h} is literal EFX and has m_W < w_W(U) = η_W < f_W, w_J(P) ≥ f_J and w_K(Q) ≥ f_K. Every eligible partial allocation, with *any* number of free goods and arbitrary actual owners other than its nominee, gives that nominee at most η_W. None can reach its own marker by badness. The same f and ordinary price rows apply to all nominations; the named rooms, holders and spare are chosen independently for each nomination. Only now form the labelled pair book of row i, consisting of actual ordinary pairs worth at least f_i, and the physical union of these books. W3 proves no activity, matching or count assertion about them.

## Safe and unsafe changes of marker

If f′ also lies in the same upper last gaps, specifically f′ᵢ < Γᵢ and every ordinary value s < Γᵢ satisfies s < f′ᵢ, then for every ordinary s the comparisons s < fᵢ and s < f′ᵢ both mean s < Γᵢ. Comparisons above or equal to the markers likewise both mean s ≥ Γᵢ; equality to a marker cannot occur. The empty set and singleton prices give positive, strict common-favourite validity. All stock tests and bare-holder head tests therefore coincide. Badness holds at f′: a four-funded partial or complete with a mounted h gives stock, and complete with bare h gives the same bare complete allocation at f. For each nominee at both bad markers every eligible allocation has h bare elsewhere. Its EFX conditions are ordinary cross-room inequalities and upper comparisons at the bare holder; its other conditions are lower funding comparisons. Thus the entire eligible families and their attained ordinary maxima coincide. An original one-free witness can be kept and every individual ordinary pair book is unchanged. Full subset genericity at f′ additionally requires avoiding every difference of ordinary subset sums. We do not infer invariance at arbitrary new markers.

If only the nominee’s own coordinate changes within (η_a,f_a], the exact one-coordinate slice implies the new marker is bad. In eligible boards the changed row is never the bare holder and its funding is not required, so all of this nominee’s eligible boards, its maximum and its old one-free witness survive. No corresponding result is automatic for the other nominees. At the separate lower-gap vector constructed above, padding a maximal nominee’s room with the free good strictly raises its ordinary value by positivity and therefore reaches its marker, because no ordinary subset value intervenes. This additional padding claim **is not** available at the upper marker. A change of marker never changes an ordinary raw price, but can change which pairs pay and who sponsors them.

The same-upper-gap assertion includes Pareto terminality but not a numerical tie-breaker. In any comparison of the own utilities of two eligible boards, each row compares two ordinary sums, its marker with itself, or an ordinary sum with its marker; all these orders, including strictness, are unchanged. At a bad marker any Pareto improvement of an eligible maximiser must itself be an eligible maximiser. Thus the Pareto-terminal family is unchanged. Maximising the numerical sum of own utilities across that family can select a different board when the bare-holder label varies. Use a fixed physical ordering to select the same witness if desired. None of the lower-gap arguments asserts that the eligible family or Pareto terminality transfers through a change of several coordinates.

## Three additive agents

Chaudhury, Garg and Mehlhorn, *EFX Exists for Three Agents*, arXiv:2002.05119. The imported theorem gives complete EFX for three additive agents.

## One additive agent and two monotone agents

Akrami, Alon, Chaudhury, Garg, Mehlhorn and Mehta, *EFX Allocations: Simplifications and Improvements*, Theorem 1, arXiv:2205.07638. The imported theorem gives complete EFX for three monotone agents when at least one valuation is additive.
