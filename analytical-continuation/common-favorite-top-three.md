# Two-agent completion while retaining both entering receipts

**Two-agent completion while retaining both receipts.** For two agents with strictly positive additive values, every partial EFX allocation can be completed at EFX while weakly increasing both agents' own values. Here the inventory may have any finite size.

Among partial EFX allocations retaining both initial floors maximize the sum of the two receipts and then the assigned cardinality. Call the packets X_1,X_2. If both strictly envy the other's whole, trading the packets strictly improves both and gives envy-freeness, contradicting maximality. Suppose c remains free. Whenever we choose an inclusion-minimal subset K of X_i+c strictly exceeding either of the two agents' current receipts in that agent's row, every physical deletion of K is affordable at both old receipts. Such a subset exists since i strictly prefers X_i+c to X_i.

If row 1 envies row 2's whole, row 2 does not envy row 1's whole. Choose such K inside X_1+c. If row 1 strictly prefers K to its old receipt, give it K and retain X_2: row 2 pays all its heads, and row 1 improved against its old rival. Otherwise K strictly improves row 2. Give it K and give X_2 to row 1. Both improve. The heads of K remain affordable, and row 2 covers its own old X_2 even whole. Thus this case, and its symmetric case, contradicts maximality.

It remains that neither agent envies the other's whole. For each i choose such K_i inside X_i+c. If its old owner wants K_i, retaining the other packet and awarding K_i is the preceding one-owner improvement. Otherwise only the other agent wants K_i. As no one envies X_i whole, nonnegativity puts c in K_i. Let T_i=K_i−{c} and B_i=X_i−T_i. For row i and its peer j the four comparisons are

    v_i(T_i+c) ≤ v_i(X_i) < v_i(T_j+c),
    v_i(T_j+B_j) ≤ v_i(X_i) < v_i(T_j+c).

Thus row i strictly prefers T_j to T_i and B_i to B_j: its own bottom costs at least c, while the other bottom costs less than c. Give each row T_j+B_i. These disjoint packets strictly improve both receipts, and each row strictly prefers its new packet to the entire opposite one. This contradicts maximality and proves the completion assertion.
