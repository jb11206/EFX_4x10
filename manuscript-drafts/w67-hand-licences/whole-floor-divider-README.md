# A whole-receipt floor for a divider with two shared paid anchors

This is a separate strengthening of the asymmetric-divider shared-pair theorem. Four labelled agents have nonnegative additive real values on ten distinct goods. Let $h$ be their common weak favourite, $f_i=v_i(h)$, and say an ordinary set is paid at $i$ when its value is at least $f_i$. Literal EFX checks every actual rival deletion, including a deletion of a zero-priced atom.

Let $P,Q$ be two disjoint ordinary physical pairs; write $S$ for the other five ordinary goods. Both $X$ rows pay $P$, both $Y$ rows pay $Q$, and the four cross keys between $P,Q$ are unpaid at both $X$ rows. For either $Y$ row $j$, write $p_j=\max_{p\in P}v_j(p)$, $q_j^+=\max_{q\in Q}v_j(q)$, and $q_j^-=\min_{q\in Q}v_j(q)$.

**Theorem.** Suppose $q_j^+\ge p_j$ at both $Y$ rows. Suppose at one $Y$ row (the divider) $q_j^-+v_j(S)\ge p_j$. If there is no four-funded literal EFX partial seed, there is a complete literal EFX with $h$ bare.

## Proof

As in the shared-pair argument, assume no bare completion as well as no seed. A smallest paid proper subset $U$ of $S$ would have every literal head unpaid at every row. Give $U$ to its payer, $P$ to an $X$ row not the issuer, $Q$ to a $Y$ row not the issuer, and bare $h$ to the fourth row. Such choices exist because each pair has two distinct same-side payers. This is literal EFX and fully funded, so no such subset exists. If some row values $S$ at least its largest atom in $P\cup Q$, using the same roles with $U=S$ gives bare complete EFX: the other rows cover every proper $S$ head and the receiver covers both pair heads. Thus $v_i(S)$ is strictly below the largest $P\cup Q$ atom in every row.

Consequently $v_j(S)<q_j^+$ at $Y$; at $X$, $v_i(S)<\max_{p\in P}v_i(p)$, because a weakly dearer crossing atom would pay a forbidden cross key. Give bare $h$ to one $X$ row and $P$ to the other. The divider assigns $Q\cup S$ by globally descending greedy to two rooms, always placing the next good in the currently cheaper room. The first good is a largest $Q$ atom, strictly above every atom in $S$. Until the second $Q$ good is processed the other room's receipts consist only of goods in $S$, whose sum is strictly below the first $Q$ atom. Thus the anchors are separated, including ties.

In fact the divider's smaller final receipt is at least

$$
\min\bigl(q_j^+,\,q_j^-+v_j(S)\bigr).
$$

Until the room opposite the initial largest $Q$ atom reaches that atom's value, it receives each next good by the greedy rule. If it never reaches that value, it ends with precisely the other $Q$ atom and all of $S$. If it reaches that value, both rooms are then at least $q_j^+$ and their prices only increase. This proves the displayed inequality also at ties. The divider thus pays every $P$-head from **either** final receipt. The other $Y$ row chooses a favourite whole room; it pays every opposite-room head and gets a whole worth at least its own largest $Q$ atom, hence all $P$ heads. The divider can accept either room literally: in the larger room deleting its last appended atom leaves its own formerly cheaper current value, no larger than the other room's final value, and this deletion attains the largest head by descending order. The reverse direction follows by nonnegativity.

At each $X$ observer either $Y$ room is one $Q$ atom and a subset of $S$. Its whole price is at most $v_i(q)+v_i(S)<v_i(q)+\max_{p\in P}v_i(p)<f_i$. This is paid by either $X$ receipt; the remaining physical rival singleton heads are immediate. The full allocation is literal EFX with bare $h$, the contradiction.

## Exact P4 corollary and remaining budget

Take paid keys exactly $ab,bc,cd$, with both $X$ rows paying only $ab$ and both $Y$ rows paying both $bc,cd$. At either $Y$ row, $b>a$ (compare paid $bc$ with unpaid $ac$), and $c>b$ (replacing $c$ by a weakly dearer $b$ in paid $cd$ would pay absent $bd$). Thus with $P=ab,Q=cd$ the chooser condition holds at both $Y$ rows. Since $bc$ is paid but $bd$ is unpaid, $c>d$ there too. The divider condition becomes $v_j(d+S)\ge v_j(b)$ at either $Y$ row. This closes that part of this support chart.

The possible residue of that chart is $v_j(d+S)<v_j(b)$ at **both** $Y$ rows. More general P4 support assignments are not covered by this statement.

For the low-whole-price case see `p4-1166-complete/README.md` in the expanded W6 complement. That case is not a premise of the divider proof.
