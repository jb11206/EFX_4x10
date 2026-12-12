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

