# Two active rows in a triangle-free graph: eight edges suffice as an upper bound

**Statement (worksheets 68, 76, 84, 92, 100 and 108).** Let four labelled agents have nonnegative additive values on nine distinct ordinary goods I and one strict common favourite h. Divide each row by its positive value for h, so the marker is 1 and every ordinary singleton is worth less than 1. This does not change any head, payer, or owner. A pair is paid by a row if its value is at least 1 at that row. Suppose precisely two agents pay any ordinary pair, and that the union of all paid pairs has no triangle. In a bad profile there is neither a complete literal EFX allocation nor a literal EFX partial allocation with all four receipts funded (each worth at least 1 to its owner).

Nominate an active agent A whose pair book has the larger cardinality, allowing a tie. The source theorem gives a partial literal EFX allocation at these same prices in which A's ordinary room R is worth strictly more than any of its singletons but less than 1, another agent holds bare h, the two ordinary continuing rooms are funded at their actual owners, and one ordinary good e is free. **Under these hypotheses the union has at most eight edges.** The proof uses this one source only and does not use its maximality. It suffices at the selected positive generic marker; the arguments below use nonnegative prices. Literal EFX checks all one-good deletions from rival rooms, even when the deleted good has value zero.

**1. The two actual pair books.** Suppose the union has at least nine edges. Choose an ordinary good of maximum value at each active row; call the chosen goods p at A and q at B. Every paid pair in a row contains the chosen good: a pair that avoided it would make two more paid pairs by replacing either endpoint by the chosen good, giving a triangle. If p=q, the union has at most eight edges. If p≠q and pq is paid, every other good can be adjacent to at most one of p,q; this again gives at most eight. Thus the two books are disjoint stars of the form pP, qQ for actual leaf sets P,Q in the seven exterior goods F=I∖{p,q}. Here pP denotes the pairs px for x∈P. Write a=|P|, b=|Q|. We need only

- 7≥a≥b, a+b≥9, so a≥5 and b≥2;
- |P∩Q|≥a+b−7≥2;
- A(x)>A(q) for each x∈P since A(px)≥1>A(pq), and B(q)≥B(z) for any ordinary z.

These statements involve actual prices, not realizability claims about combinatorial books.

**2. An inactive exterior triple and a bare owner.** If an inactive agent funds an exterior triple T, then Q⊆T. Otherwise choose y∈Q∖T, then x∈P∖(T∪{y}); a≥5 guarantees x exists. Give A the pair px, B the pair qy, the inactive agent T, and the last agent bare h. These disjoint rooms are funded. Every head is a singleton, a globally unpaid exterior pair, or empty. Hence this is a forbidden four-funded partial.

In A's actual source, |R|≥2. Every funded ordinary room has size at least two, or at least three at an inactive owner. If B owned bare h, the ordinary widths would be exactly 2,3,3 since eight ordinary goods are assigned. Append e to R. A weakly improves, the inactive owners buy every new pair-head, and all remaining rival rooms are unchanged. If this is not complete literal EFX, B vetoes a physical pair K⊆R∪{e} with B(K)>1. Give A bare h, B the pair K, and leave the two inactive tripods untouched. A and B improve, so still pay all heads of the unchanged rooms; the remaining new heads are singletons or empty. This too is forbidden four-funded literal EFX. Thus B is an ordinary continuer.

Write the actual source as A:R, B:V, D:Z, C:{h} with e free. C,D are the two inactive agents, and Z is funded. The only ordinary widths (|R|,|V|,|Z|) are (2,2,4), (2,3,3), (3,2,3).

**3. The surviving source forms.** At (2,2,4), the funded V is an actual B-pair qy. Append e to R. The new pair-heads avoid q, so are below 1 at B, and are affordable to C,D because neither pays any pair. A improves and comparisons to unchanged rivals persist: this completes literal EFX.

At (2,3,3), again append e to R. Unless this completes EFX, B must veto a pair-head qy, y∈Q, in R∪{e}. In particular q,y are disjoint from Z. At (3,2,3), the old funded pair V itself is qy with y∈Q, again disjoint from Z. In either case the inactive funded triple Z cannot be exterior: it omits y, so would contradict section 2. It avoids q, hence Z={p,u,v} for two exterior goods u,v. The old literal comparisons at A give A(pu),A(pv)≤A(R)<1. Consequently u,v∉P. Since a≥5 and F has seven goods, a=5 and F∖P={u,v}. These implications exhaust all higher-degree cases as well, *without requiring the smaller degree to be four*.

- **Form I, widths (2,3,3).** The funded B-room V is a triple X⊆P, since Z uses p,u,v and the veto uses q outside V. Put W=P∖X (two goods). The physical identities are R∪{e}={q}∪W and Z={p,u,v}.
- **Form II, widths (3,2,3).** We have V={q,y}, y∈P∩Q, Z={p,u,v}, and P=R ⊔ {y,e}.

**4. Complete Form I.** Every member of W costs more than q at A, so A(W)≥A(R)>A(p). Choose any z∈X. Give
```
A: W ∪ {z}       B: {q} ∪ (X ∖ {z})       D: {p,u,v}       C: {h}.
```
All ten goods occur once. A(W+z)>A(p+z)≥1; B(q+X−z)≥B(X)≥1. The unchanged owners are funded. At A, B's heads avoid p and the two possible p-heads in D's room are pu,pv, neither paid by A. At B, A's and D's heads avoid q. Inactive agents pay every ordinary pair-head. Heads of bare h are empty. This is complete literal EFX.

**5. Complete Form II.** Put K=P∩Q; |K|≥2. Choose a two-element subset Y⊆P meeting K with minimum price at A. Let X=P∖Y. The pair {y,e} was eligible, hence A(X)≥A(R). There are two disjoint eligible pairs: choose two different members of K and match each to a different member of the other three elements of P. Their summed price is at most A(P) by nonnegativity, so the minimum A(Y)≤A(P)/2 and A(X)≥A(Y). Give
```
A: X             B: {q} ∪ Y                 D: {p,u,v}       C: {h}.
```
The allocation is complete. B is funded because Y meets Q. At A the largest head of B's room is Y, since both its goods cost more than q at A. The new A receipt pays that head and all of D's unchanged heads, which R already paid; it need not be funded. For B, A's and D's heads avoid q and are all below 1. Both inactive agents retain funded receipts and pay all ordinary pair-heads. The bare singleton's head is empty. This gives complete literal EFX, the final contradiction.

Thus each of the six exact edge counts 9–14 is impossible under its corresponding assigned inlet. The upper count 14 here follows simply from two disjoint stars with seven possible leaves each. The proof does not assert the other, stronger, standalone conclusions sometimes recorded under these worksheet numbers when the global bad-profile hypotheses or the designated singleton floor are removed. Nor does it prove the common source theorem or the separate four-funded completion theorem. Self-deletions, if included, always follow by nonnegativity.
