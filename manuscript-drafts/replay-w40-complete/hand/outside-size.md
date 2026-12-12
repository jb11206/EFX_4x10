# Sharp prescribed-pair budgets with a common outside favorite

Fix an agent $W$, its prices on ten goods, and the physical pair $P=\{p,q\}$ to give it. The three outside agents share a weak favorite $h\notin P$. Write $V$ for the seven goods outside $h,p,q$, and $R=V\cup\{h\}$. The required outside floor is $b_i=\max(v_i(p),v_i(q))$. Write $T_k$ for the sum of $W$'s $k$ dearest singleton prices on $V$, with physical multiplicities, and write $a=v_W(h)$.

**Theorem.** Suppose that some two of the three outside agents can divide $V$ at complete two-agent EFX with each reaching its floor $b_i$.

* If this division can give both agents nonempty packets, the exact uniform sufficient budget at $W$ for a complete EFX allocation giving it $P$ and giving each outside agent a nonempty packet is $\max(T_5,a+T_2)$.
* If the input and output allow empty packets, the exact uniform sufficient budget at $W$ for giving it $P$ at complete EFX is $\max(T_6,a+T_2)$.

Uniform sharpness means that for any fixed prices at $W$ below the respective budget, there is a choice of the outside prices satisfying the stated hypotheses for which giving $W$ its prescribed pair is impossible. Every physical good may be deleted, including a good with zero price to its observer.

## The size of a packet containing the outside favorite

The [capped-receipts theorem](three-agents-eight-goods-with-capped-initial-receipts.md) converts the two-agent cut on $V$ into a complete three-agent EFX allocation of $R$ meeting all three $b_i$. We can arrange that either $h$ is bare or *all three packets have at least two goods*. To see this, first increase the price of $h$ by $\varepsilon>0$ in each outside row without changing any price on $V$ or either original marked price. The same cut still certifies the floors. With $h$ strictly above every other atom, if $h$ has a companion, deleting that companion exposes at least $h$. Each of the two other recipients must therefore have at least two goods. Passing to a recurrent labeled allocation as $\varepsilon$ decreases to zero retains the packet sizes, EFX and the floors.

In the nonempty version one can obtain this size alternative and nonemptiness simultaneously. On $V$ first add tiny positive perturbations to every price in each row and, in each of the two cut owners' rows, add a vanishing bonus on one own good greater than the sum of all the tiny perturbations in that row. This retains the specified EFX cut, its nonemptiness and its outside floors. Add a still larger vanishing bonus to $h$ in every row to keep it strictly above all other atoms. The capped-receipts theorem gives a complete EFX allocation of $R$ with the floors at each perturbation. Positivity forces all three packets to be nonempty. When $h$ has a companion the preceding cardinality argument still applies. Take a recurrent allocation on approaching the original prices.

If $h$ has a companion, a rival packet has size at most four because all three have size at least two. A deletion containing $h$ costs at most $a+T_2$ at $W$, and a pure deletion costs at most $T_3$. If $h$ is bare, the other two packets partition $V$. With both nonempty the largest pure head costs at most $T_5$. If emptiness is allowed it costs at most $T_6$. The asserted budget covers every deletion seen by $W$. In the reverse direction all three outside rows pay both heads of $P$ from their floors.

