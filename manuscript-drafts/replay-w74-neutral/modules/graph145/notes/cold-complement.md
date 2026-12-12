# Pro 074: a robust four-set forces a cold five-good complement

**Complete count-free lemma at the unchanged original prices.** This does not by itself close Pro 074. It supplies a new exact necessary condition for every surviving original book and a direct literal exit whenever that condition fails.

## 1. Precise statement

There are four actual labelled agents, nine ordinary physical goods `I`, and a separate common favourite `h`. Valuations are additive and nonnegative. Put `f_i=v_i(h)` and assume each ordinary singleton is at most `f_i` in its observer's row. The positive generic strict-common-favourite inlet of Pro 074 is a special case. Throughout, suppose there is no literal four-funded EFX partial and no complete literal EFX allocation.

Call a physical four-set `H subset I` **robust** if, for every omitted actual row `i`, its four actual goods admit a partition into two physical pairs

`H = P dot-union Q`

and two distinct actual agents `b,c`, both different from `i`, such that `P` funds `b` and `Q` funds `c` at their original thresholds. The partition and the two sponsors may depend on `i`. No witnesses from different omissions are combined.

Let `U=I minus H`, so `U` consists of exactly five actual goods.

**Theorem.** For every robust `H`:

1. `v_j(U)<f_j` for every actual row `j`.
2. If for some row `i` the whole physical packet `U` buys all singletons of `H`, then complete literal EFX exists.
3. In particular, every ordinary good which is greatest in any actual row must lie in `H` under the bad-profile hypothesis.

No graph count, minimum cover, individual paid-clique bound, paid-pair isolation, nominated source, eligible maximum, or marker movement is a premise.

## 2. Cold-complement proof, with every literal head

If the first conclusion failed, some subset of `U` would fund at least one actual row. Among all such physical subsets choose one, `T`, of minimum cardinality, and choose one actual issuer `i` which it funds. Minimality is global over the four rows. For every actual `t in T` and every actual observer `j`,

`v_j(T minus {t}) < f_j`.

Otherwise that strictly smaller physical subset would fund an actual row and contradict the choice of `T`.

Use the robust `H` witness for this particular issuer `i`, naming its two distinct other sponsors `b,c` and its actual pairs `P,Q`. Give the fourth actual agent `d` bare `h`. The physical allocation is

`i:T, b:P, c:Q, d:{h}`.

The packets are disjoint: `T subset U`, whereas `P,Q` partition `H`, and `h` is not ordinary. The four owners are different and all four fund their original favourite thresholds.

Every deletion head of `T` is below every observer's threshold by minimality. Every actual deletion from either pair leaves one ordinary singleton, affordable from each observer's favourite floor. Deleting the sole actual good of `{h}` leaves the empty set. Self-deletions are affordable by nonnegativity. These are all physical head types, so the displayed allocation is a literal four-funded EFX partial. This contradicts the inlet and proves that even `U` whole is underfunded in every row.

No good of `U` has been deleted from the underlying problem: unassigned goods are allowed only in this explicitly funded partial exit.

## 3. Complete allocation when one row buys the pair atoms

Suppose `v_i(U)>=max_{g in H}v_i(g)`. Use the robust witness omitting that actual row `i` and allocate

`i:U, b:P, c:Q, d:{h}`.

This assigns all ten original physical goods exactly once, with widths `5,2,2,1`. Row `i` buys every actual head of `P,Q` by the displayed singleton bound, and the empty head of bare `h`. The other three rows fund their own favourite thresholds; by Section 2 each buys `U` even whole, hence buys every one of its five literal deletion heads. They also buy every pair head and the empty marker head. Self-deletions again follow from nonnegativity.

Thus this is complete literal EFX. The wide recipient `i` need not fund its own favourite, and no such premise is inserted.

If `U` contains an ordinary maximum in row `i`, then nonnegativity makes `U` buy every ordinary singleton, so the hypothesis just used holds. Consequently the bad profile forces every ordinary maximum of every row to belong to `H`.

The sharper remaining inequality, useful even without singleton information, is

`v_i(I minus H) < max_{g in H}v_i(g)`

for every actual row and every robust `H`.

## 4. Simultaneous intersection of every robust four-set

Let `mathcal H` contain **all** robust physical four-sets at the actual book, and put

`C = intersection_{H in mathcal H} H`,

using `C=I` if `mathcal H` is empty. The result above applies separately to each `H` without changing prices. Every true ordinary maximum at every row must therefore lie in this one physical intersection `C`.

For a finite necessary-book checker, let `TopCandidates_i` be any sound superset of the possible actual ordinary maximum labels of row `i`. A book can be excluded whenever

`TopCandidates_i intersection C = empty`

for any row `i`.

Two sound ways to obtain the candidates are:

- Use every vertex of maximum degree in that row's actual threshold graph. If `u` is an actual greatest singleton and `v` any other good, every funded `vw`, with `w` distinct from `u,v`, implies funded `uw` by monotone replacement. Hence `deg_i(u)>=deg_i(v)`; an actual maximum cannot be omitted by this candidate set. For an empty book all nine labels are candidates.
- Begin with all nine labels, derive strict ranks from an actual paid `uw` and cold `vw`, namely `u>v`, and close these ranks transitively. A label with an incoming proved strict domination cannot be an actual ordinary maximum. Again retain all other labels, even if some are not price-realizable.

An abstract surviving candidate is never declared to be the actual maximum. The filter excludes only when **none** of the possible actual choices can satisfy the proved intersection condition.

## 5. Exact finite robustness predicate

For an actual physical pair `P`, write `Sigma(P)` for its entire original nonempty sponsor set. For a fixed decomposition `H=P dot-union Q` and a fixed omitted row `i`, distinct available sponsors exist exactly when

`Sigma(P) minus {i}` and `Sigma(Q) minus {i}` are both nonempty,

and their union has at least two actual rows.

To determine robustness, test the three possible perfect matchings of the four physical goods, discarding any matching with a globally missing edge, separately for each of the four omissions. All four omissions must succeed; they need not succeed on the same perfect matching. Every coauthor remains in these sets. Repeated row masks still represent distinct actual owners.

This predicate and the proofs above are a source-to-terminal justification for the exact support filter. It is not a sampling claim and needs no floating-point arithmetic.

