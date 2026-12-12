# One initially funded ordinary room: the fixed-room exchange

The exchange used by the scalar split guard is the fixed-room argument below. The standing inlet supplies the designated maximum and the two continuing rooms as in [Worksheet 3](../manuscript-drafts/replay-w3-complete/README.md). For completion from a four-funded start see [Worksheet 2](../manuscript-drafts/replay-w2-neutral-reading/README.md).

**Theorem.** One specified row W has a favourite h of value f. Let O denote the nine other goods, T their total price at W, and M the highest ordinary singleton price at W. Define
$$
B=\max\{2M,min(3M,3f/2),min(4M,4f/3)\}.
$$
If T≥max(3f,2f+B), then a complete literal EFX allocation exists.

The same statement holds with B replaced with the exact finite bound
$$
B_*=\max\{v_W(P):2\le |P|\le 4, H_W(P)<f\},
$$
using zero if the family is empty. Here H_W(P) is the highest price of any actual physical one-good deletion from P. It also implies the simpler sufficient criterion T≥3f+M, since B≤f+M for M≤f. For f≤2M one can equivalently write the explicit bound as T≥3f+max(2M−f,f/2): the three-good cap becomes 3f/2 and the four-good cap cannot dominate.

### Starting allocation including exact tied/zero prices

If the rows can choose different favourites, invoke the known classification. Otherwise h is their unique common favourite. Suppose no complete EFX at the original prices. The exact common-favourite four-funded theorem rules out any four-funded partial EFX there. Both failures are open conditions by finiteness of the labelled owner maps and closedness of their receipt/deletion tests. Approximate the original instance with positive subset-generic prices keeping the strict common favourite and both failures. The known labelled critical theorem supplies an EFX state at each approximation with three funded active agents: H on bare h, two other agents on ordinary packets of size 2–4, W receiving over its greatest ordinary singleton, and one unallocated ordinary good. Any recurring labelled map has those properties at the original prices with weak inequalities, except that W’s receipt may fall to equal the greatest ordinary singleton. W remains strictly under f because otherwise the recurring map itself would be four-funded. Thus at the original prices every literal head of the two active ordinary packets has W-price <f. The entire argument below uses the original prices, so the numerical premise need not survive the perturbation.

We use the known **guard lift**: three disjoint internally EFX ordinary receipts funding their three owners can be augmented to a four-funded partial EFX allocation. Give bare h to the omitted row. If it objects, give it a most valuable actual rival head and give h to the owner of the trimmed packet. Each continuing ordinary owner already paid the new packet even whole, and the incoming owner pays the other rival heads from its maximal choice. Each such move releases a physical ordinary good, so the procedure terminates at four-funded partial EFX.

### A general minimal offer

At any working state keep H:h and two actively funded ordinary rooms that are internally EFX with H. Give W the full ordinary complement of the two rooms. Suppose W pays all their literal heads and every active ordinary head has W-price <f. If no active row rejects a literal head of W's full packet, the result is complete. Otherwise choose a minimum-cardinality subset S of W's full packet strictly preferred by any active row to its own current receipt. A rejected head is a candidate, so S is proper. By minimality every literal head of S is paid by all active old receipts, including if its deleted good is zero-valued at that observer.

- If v_W(S)≥f, give W:S and keep all three active rooms. The active rows pay every head of S, and W:S pays every old active head from its floor. This is a four-funded partial EFX allocation.
- If H champions S, give H:S and keep the two ordinary active owners. Row H improves from h and pays the old heads; the other two pay S heads by minimality. These are three funded mutually EFX ordinary packets, and guard lift applies.
- Otherwise a champion is an ordinary active owner. Giving it S strictly improves its receipt and preserves the internal EFX and true funding of the actives. In any nonterminal continuation S is wholly W-unfunded, so its heads are still <f at W.

### No initially W-funded active room

If neither starting ordinary active room funds W, both cost <f in W. Since T≥3f, their full complement costs >f, so W pays every active head. Use the minimal-offer steps above, recomputing the full W complement after every nonterminal ordinary replacement. The replacement S costs <f in W, thus both ordinary active rooms remain wholly below f in W. The new complement continues to cost >f and pay all heads. Each iteration strictly increases the sum of the two fixed ordinary active owners' own receipts, with the other unchanged. Finiteness of physical assignments forces a complete or four-funded exit.

### Fix an initially W-funded ordinary room

Otherwise choose one starting active ordinary packet P which funds W and keep it fixed at its current owner R; let D own the other packet Q. Every fixed P head has W-price <f, regardless of P's width. Put W on the full complement after excluding P,Q. Initially this preserves W's own receipt by nonnegativity and pays all old heads.

For the price cap, put s=|P|, where 2≤s≤4. Since the cheapest of s physical atoms costs no more than their average,
$$
H_W(P)=v_W(P)-\min_{p\in P}v_W(p)\ge \frac{s-1}{s}v_W(P).
$$
Since H_W(P)<f and each ordinary price is ≤M, we have v_W(P)≤min(sM,sf/(s−1))≤B. It is also ≤B_* by definition. Thus the stock outside P costs at least 2f. In this fixed-P loop, continue to require that W's full complement pays all active heads and both active heads cost <f in W.

The first two minimal-offer exits above still apply. If R champions S, give R:S and W the vacated P, keeping D:Q,H:h. The new W receipt really funds, so pays Q and S heads; the other actives still pay the old P heads by old EFX (R from its now improved receipt pays heads of its own old P), and pay all S heads by minimality. This is four-funded even if P had more than two goods. Otherwise D champions S, and in a nonterminal step S is wholly below f at W. Exclude P and the new S; the rest costs >f since the total outside P is ≥2f. Giving that complement to W pays every P and S head from its floor. Active EFX and funding persist as explained. Only D's receipt increases on each repetition, so finiteness again forces an exit. The established funded completion theorem finishes whenever a four-funded seed arises. All comparisons are against actual deletions.
