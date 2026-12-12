# Worksheet 11 — actual-source and individual-cap audit

> The component below is used at the exact input in [the twenty-edge proof](PROOF.md).

**Status (5 December 2026):** the actual per-row cap ten can be reused at the
standing input of Worksheet 11, after supplying the separately sourced original
no-K4 theorem. The proof does not require a third pair-active row and does not
transfer a lower-price graph to the upper marker. The two exact packages described
below were checked in the earlier edition using standard Python.

This file audits a dependency of the twenty-pair argument. It is not, by itself,
a proof that every twenty-pair input is impossible.

## 1. Precise statement that is available

Let the ordinary inventory $I$ consist of nine physical goods and let $h$ be
the strict common favourite of four labelled agents. Ordinary values are positive
and subset-generic; the actual marker quotes $f_i=v_i(h)$ avoid the finitely many
relevant ordinary subset equalities. Suppose there is no complete literal EFX
allocation and no four-funded partial literal EFX allocation. Suppose also that:

1. no row funds all six pairs of a physical four-set at these original prices;
2. for each designated row $A$, the true eligible maximum $\eta_A$ is attained
   by a one-free physical map with $A$ ordinary, another row on bare $h$, the
   other two ordinary owners funded, all literal EFX comparisons valid, and
   $m_A<\eta_A<f_A$, where $m_A$ is the largest ordinary singleton at $A$;
3. the actual downward-slice equivalence supplied by the shared eta theorem is
   available. A direct proof of the portion used below is given in section 3.

Then every row funds at most ten distinct physical ordinary pairs **at the
original marker vector**. No assumption about the number of active rows occurs.
In particular the theorem applies at the genuine simultaneous upper marker of
Worksheet 11. It does not claim that the internally relowered market has the
same graph, payers, omission thresholds, or continuing owners as the original.

See [the individual cap-ten argument](../../../manuscript-drafts/replay-shared-cap-ten/HAND-LICENCE.md) and [the exact evidence](../../../manuscript-drafts/replay-shared-cap-ten/RECEIPT.md). The original cap archive SHA-256 is `046736e7ff63c36765ebcdba3ca36e07e7d79f3ed8442ef84ee1aa2cecd5e79b`.

## 2. Why the original summary was not enough

An earlier coverage summary used unnamed “corresponding hand reduction and exact
certificate” references. Its naive reading would reapply a near-upper theorem
after lowering one row below an ordinary pair price. That reading is invalid:
the changed row need no longer be in the last gap below its omission threshold.

The [replacement hand proof](../../../manuscript-drafts/replay-shared-cap-ten/HAND-LICENCE.md) supplies the needed licences for
an actual eta-tight one-row market, with no relowered Gamma premise. This is the
version used here. The earlier 200-chart row-eleven ledger is not a substitute
for the 382-chart actual eta-tight row-eleven source.

This uses the independent [original no-clique result](../../../manuscript-drafts/replay-original-no-k4-hand/README.md).
That theorem has the attained-source inlet and explicitly does not assume three
active rows or cap ten. Its proof is a separate dependency and is not established
merely by citing this cap audit. The shared
[same-marker source](../../../manuscript-drafts/replay-w3-complete/README.md)
does not itself prove no K4 or a pair cap.

## 3. Actual one-coordinate transport, with physical owners retained

Fix one original row $A$ and write $\eta=\eta_A$. Change only $A$'s value of
$h$, from $f_A$ to $x$ with $\eta<x\leq f_A$. Every ordinary value and every
other row's full value function is unchanged.

First consider any eligible map with $h$ bare at a row other than $A$. All
comparisons made by $A$ against ordinary rooms are unchanged. The only head of
bare $h$ is empty. Every comparison made by another row is unchanged. Funding
of the three other owners is unchanged. Thus the entire physical eligible family
with bare $h$ outside $A$ is independent of this coordinate change. Its true
maximum remains $\eta$, and a fixed actual maximizing packet remains the same
physical packet. It is unnecessary to select a witness from a different price
profile and pretend that it has the old owners.

The changed market is still bad. If a changed complete allocation has $h$ bare,
restoring $f_A$ preserves EFX: if $A$ owns $h$, its own receipt increases;
otherwise its comparisons with the bare marker test only the empty head. If
$A$ owns a mounted $h$, restoring its value again only increases its own
receipt. These cases would already give an original complete allocation.

In the remaining changed complete case $h$ is mounted at $B\ne A$. Remove
that entire marked room. The remaining three ordinary rooms are internally EFX;
the exposed head containing $h$ gives $A$'s receipt at least $x>\eta$ and
funds each of its two continuing ordinary peers at its unchanged marker.
Propose bare original $h$ at the omitted owner. Apply the literal maximum-head
guard exchange: a rejecting bare holder receives its most valuable rejected
ordinary head and the displaced ordinary owner takes bare $h$. Every step
preserves internal EFX, funds the entering owner at its original quote, and
strictly decreases the number of allocated ordinary goods. If $A$ is displaced,
all four original owners become funded after the finite guard process. If not,
$A$ retains its receipt $>\eta$ with all three original peers funded. Both
outcomes contradict an original hypothesis.

The same argument excludes a changed four-funded partial. If $h$ is free, the
three ordinary recipients other than $A$ already form an original funded stock.
If $A$ holds $h$, discarding its room leaves such a stock. If another row holds
$h$, discard its room and apply the preceding guard exchange to $A$'s ordinary
receipt, which is at least $x>\eta$. Thus no changed funded partial exists.

For the finite secondary conditions actually used by the cap generators, choose
among the original one-free eligible maps attaining $\eta$ a map maximizing the
sum of the three other owners' own receipts. A swap of the free good into one of
their rooms, with all other receipts unchanged and EFX preserved, would still be
a one-free eligible maximizer and would strictly increase this finite objective.
Such a swap is therefore forbidden. This is sufficient for the actual pair-swap
and triple-swap denials in the generators; no stronger joint selection of
different designated-row witnesses is required.

## 4. The first-clique bridge supplies the pure-pair budget at eta

Let $p_1,p_2,p_3,p_4$ be the four most valuable ordinary goods at row $A$, in
decreasing order. The most expensive pair outside its top two is
$Q=\{p_3,p_4\}$. Assume for contradiction that $v_A(Q)>\eta$.

Original no-K4 implies $v_A(Q)<f_A$. Choose $x$ strictly below $v_A(Q)$ but
above $\eta$ and every strictly smaller ordinary pair price, while avoiding all
relevant exceptional equalities. This is possible because the spectrum is finite and
ordinary subset sums are distinct. By section 3 the changed market remains bad
with the same eligible maximum.

At this shifted quote exactly one physical four-clique can be paid: the actual
four largest ordinary goods at $A$. Every different four-set has a smaller sum
of its two least expensive members. Other rows are unchanged and retain original
no-K4. All pairs of the five goods outside this four-set remain unpaid at $A$.
This is a *first-clique* argument, not an application of original no-K4 to an
arbitrary changed market.

In a one-free $A:P,B:E,C:W,D:h$ map at these actual prices, with free good $g$,
the pool $P+g$ cannot contain two of the four clique goods: their pair would
fund $A$, have only atomic heads, and retain the other three funded rooms.
Consequently some continuer has two clique goods. Its room must be exactly a
pair $E$, since any wider room would expose an $A$-paid pair to deficient
$A$. If both continuers had exact clique pairs, the minimum strict-request
argument in section 5 would exit. Thus the remaining continuer $W$ and the pool
each contain exactly one of the remaining two clique goods.

Write those goods $s\in W$ and $r\in P+g$, and write the five cold goods
$c_1,\ldots,c_5$. Up to physical relabelling, the only layouts are:

| Chart | $W$ | $P$ | free |
|---|---|---|---|
| 0 | $s,c_1$ | $c_2,c_3,c_4,c_5$ | $r$ |
| 1 | $s,c_1$ | $r,c_2,c_3,c_4$ | $c_5$ |
| 2 | $s,c_1,c_2$ | $c_3,c_4,c_5$ | $r$ |
| 3 | $s,c_1,c_2$ | $r,c_3,c_4$ | $c_5$ |
| 4 | $s,c_1,c_2,c_3$ | $r,c_4$ | $c_5$ |

The omitted width-four $W$, width-two $P$, free-$r$ arrangement would let
$A$ replace a cold atom of its pair by $r$, strictly improving its receipt
while exposing only atomic heads. The five actual layouts, not filenames, are
the exhaustive entrance of `replay6.py`.

The complete per-clause hand licence is
[first-clique hand licence](../../../manuscript-drafts/replay-shared-cap-ten/HAND-LICENCE.md) (first-clique.md).
It was read alongside the generator. Its globally minimum funded subpackets
have every physical head underfunded at every row. Its author and disjoint-pair
clauses assign three distinct actual owners, and its exact allocation denials
test every actual head. In particular no unsupported statement that a funded
new receipt exceeds its owner's old receipt is used: whenever that comparison
is needed, the minimum strict-request budget is the old receipt or the specified
smaller escrow.

All five charts replayed to contradiction. Therefore $v_A(Q)\leq\eta$, and
every pair outside $p_1,p_2$ costs at most $\eta$.

## 5. Shared physical exchange licence used in the cap charts

Here is the principal guard calculation that prevents a bare-marker/old-room
confusion. Suppose $E$ is an actual pair held by $B$, and $E$ funds both $A$
and $B$. The actual source is $A:P,B:E,C:W,D:h$, free $g$.

If some outsider $J\in\{A,B,D\}$ funds the whole $W$, select a
minimum-cardinality subset $T\subseteq P+g$ strictly exceeding one of these
four budgets: at $A$, $\eta=v_A(P)$; at $C$, $v_C(W)$; at $D$, $f_D$;
at $B$, $v_B(E)$, except that when $J=B$ use
$\min(v_B(E),v_B(W))$. A rejected literal head of the full appended pool supplies
a candidate, so $T$ can be chosen proper. Every physical head of $T$ is at
most the appropriate budget in every row.

If $A$ claims $T$, retain the three old peers; this improves the true eligible
maximum, or funds all four. If $D$ claims it, use $D:T,B:E,C:W$: $D$ improves
from its old marker and retains its old $W$-head guards. If $B$ claims it,
use $A:E,B:T,C:W$: $A$ improves, and $B:T$ pays every $W$-head because it
exceeds either its old $E$ or, in the escrow case, the whole $W$. If $C$
claims it, use respectively

* $A:W,B:E,C:T$, when $J=A$;
* $D:W,B:E,C:T$, when $J=D$;
* $B:W,A:E,C:T$, when $J=B$.

The new $W$-holder buys all $T$-heads from its designated budget. The claimant
$C$ improves from the whole $W$, so it buys $W$'s heads. The $E$-holder
buys the old $W$-heads from its original EFX guard and all $T$-heads from the
minimum. All three ordinary rooms are funded and internally literal EFX; guard
lift exits. Thus $W$ is actually underfunded at each outsider.

A similar strict-request selection, using $A$'s whole value $v_A(W)$ as its
budget if this exceeds $\eta$, proves $v_A(W)\leq\eta$. The only nonterminal
claimant would be $C$; assigning $A:W,B:E,C:T,D:h$ would then improve $A$
while all $T$-heads are paid by the chosen budgets. This proves the separate
whole-$W$ comparison rather than substituting $f_A$ for the old receipt.

These facts imply the voucher-author clauses: a globally minimum funded subset
inside $W$, or inside $P+g$, can have only $C$ as its true author. An $A$
author funds $A$ while the old funded peers remain; a $B$ author can be placed
with $A:E,C:W$, using whole-$W$ underfunding at $B$; a $D$ author retains
the old $E,W$ stock. Their heads are protected by global minimum funding.

The additional scalar comparison used only when $E=\{p,q\}$ is also physical.
The fixed-room offer loop proves
$v_A(I\setminus E)<2f_A$. If a candidate pure head $H$ omits distinct actual
leaves $x,y$ with $v_A(q+x)>f_A$ and $v_A(p+y)>f_A$, then

$$
v_A(H)\leq v_A(I\setminus E)-v_A(x)-v_A(y)
 <2f_A-(f_A-v_A(q))-(f_A-v_A(p))=v_A(E).
$$

The distinctness of the two omitted leaves is essential and is checked by the
source. The fixed-room loop is
[one-row-total-value-threshold.md, “Fix an initially W-funded ordinary room”](../../../analytical-continuation/one-row-total-value-threshold.md),
and the associated corrected scalar statement is
[funded-pair-scalar-split-guard.md](../../../analytical-continuation/funded-pair-scalar-split-guard.md).
Neither calculation needs a Gamma last gap.

## 6. Eta-tight graph and exhaustive dense dispatch

Choose $x>\eta$ so close to $\eta$ that there is no ordinary subset price in
$(\eta,x]$, with all required generic exclusions retained. Section 3 proves that
this actual one-row market remains bad with the same eligible family. A subset
funds $A$ there exactly when its price exceeds $\eta$. Every original paid
pair is still paid, since $x\leq f_A$. Section 4 makes every newly paid pair
incident with the two true top ordinary goods $p,q$.

There are only fifteen possible rooted pairs: $pq$ and fourteen spokes. If the
original row paid more than ten, the tightened row therefore pays between eleven
and fifteen. Sort the seven other goods by the *actual* prices in this row.
Absent spokes are final segments in that order; the $p$-missing segment is
contained in the $q$-missing segment because $v_A(p)>v_A(q)$. If their lengths
are $a\leq b$, the exact paid count is $15-a-b$. Hence the possible dense
patterns are exactly

| Tightened count | Missing segment lengths |
|---:|---|
| 15 | $(0,0)$ |
| 14 | $(0,1)$ |
| 13 | $(0,2),(1,1)$ |
| 12 | $(0,3),(1,2)$ |
| 11 | $(0,4),(1,3),(2,2)$ |

For this dispatch see the hand sections on the first clique, dense cases 14–15 and 12–13, the dense index, and the case of eleven. The root and missing
leaf positions, all old widths, and the free label are assigned before any price
sign is used. Sorting interchangeable labels *within an actual room* is only a
physical relabelling. A paid pair in the deficient pool is excluded by an actual
funded replacement, and one in a wider continuing room is excluded by a literal
deletion exposing it to deficient $A$. Two old continuing pairs both paid at
$A$ exit through the minimum strict-request escrow. A marked low atom in a
deficient pair is excluded only when the actual free atom is dearer and gives a
valid atomic-head improvement.

The eleven-count generator explicitly covers all remaining physical placements:
34 charts for $(2,2)$, 91 for $(1,3)$, and 257 for $(0,4)$. It adds the
section 5 escrow consequences only if the actual continuing $E$ is paid at
$A$, and adds the scalar two-leaf charge only if $E=pq$. For an unshared
$E$, it keeps the full old-$W$ append comparison instead of importing
whole-$W$ underfunding. Substitution vetoes include the actual deficient cash
$\eta$ whenever the head might contain a root. None of these clauses assumes
that an arbitrary original unpaid subset lies below $\eta$: that statement is
used only in the deliberately eta-tight row where it was just proved.

All dense patterns are excluded by the hand exits and the independently
replayed exact charts. Thus the tightened count is at most ten. Original edge
inclusion then proves the original per-row cap ten. This proves precisely the
statement of section 1, with no claim that the twenty original union keys remain
the only union keys during the internal lowering.

## 7. Exact evidence and soundness boundary

The original evidence archive was obtained directly, not reconstructed
from a solver transcript. Its outer SHA-256 and each inner manifest were checked.
The two old one-chart archives have no inner manifest; their complete archive
hashes are recorded in the outer manifest and in the hand table.

The generators use forty real coordinates, the actual four-by-ten singleton
prices. A positive sign literal denotes a weak nonnegative linear form, its
negation a strictly negative form. A cancellation certificate lists positive
integer multipliers for a conjunction of signed forms; the vector sum must be
zero and at least one member must be strict. The conjunction is then impossible,
so its negation is a sound added clause. The replay checks the integer sum in all
forty coordinates. The remaining proof uses positive-hint reverse unit
propagation: negating an added clause and following the named older clauses must
derive a conflict. The checked terminal clause is empty. Ignoring deletion hints
retains valid previous clauses and cannot weaken soundness.

The base clauses are licensed by sections 3–6 and the named hand maps. Terminal
allocation words are checked to use disjoint physical bitmasks; a complete word
covers all ten goods, a three-room word omits the marker and has distinct actual
owners, and a maximum-denial word keeps $h$ bare at a non-$A$ row with all
other owners funded. Every nonempty target mask is tested after deletion of each
physical set bit. There is no test that the deleted good has positive value.
Empty heads can be dropped because all receipts are nonnegative. Thus a real
bad source satisfying the physical chart would satisfy every generated base and
terminal-denial clause, whereas exact cancellation plus RUP proves there is no
such sign assignment.

Fresh local readback on 5 December 2026:

| Package component | Charts replayed | Integer cancellations | RUP additions |
|---|---:|---:|---:|
| Rooted eleven | 382 | 66,104 | 115,191 |
| Centred twelve/thirteen | 87 | 28,600 | 48,193 |
| Twelve lower split | 24 | 921 | 3,236 |
| Twelve mixed q-pool | 1 | 910 | 1,211 |
| Twelve three-lower q-pool, including old redundant split fragments | 11 | 5,402 | 7,362 |
| Thirteen two-hole q-pool | 1 | 645 | 824 |
| Thirteen whole missing leaf | 8 | 6,373 | 8,873 |
| Fourteen/fifteen | 11 | 16,537 | 22,959 |
| **All executed** | **525** | **125,492** | **207,849** |
| **Needed dispatch, removing four redundant old split fragments** | **521** | **125,478** | **207,572** |
| Shifted first-clique, separate package | **5** | **9,962** | **15,413** |

All eight cap components returned exit code zero; the five-clique replay also
returned zero. The archive's published totals count only the 521 necessary
charts, so the four extra replayed old split fragments are not additional
mathematical coverage.

### Local reproduction

In the [cap-ten reader](../../../manuscript-drafts/replay-shared-cap-ten/RECEIPT.md) directory first join the eight pieces with `python3 -ISB assemble.py individual-cap-ten-replay.tgz` in a writable copy where that file does not yet exist. For a single command after assembly, use the wrapper there. The [separate first-clique archive](../../../manuscript-drafts/replay-shared-cap-ten/single-k4-five-exact.tar.xz) is also required.
Check the SHA-256 values above; for first-clique it is
`76c8c7f34ad7d7bf9a6b0165de7bb8fc4af23f25b965ea5d319b2d98269600d1`.
Alternatively, in `efx-root-cap-ten-package/` inside a fresh extraction of cap ten, run its `sha256sum -c SHA256SUMS` then
`bash replay.sh`; this invokes only standard-Python checks. In a fresh
first-clique extraction run `python3 -I -S -B replay_all.py`. These are local
commands.

## 8. Conditions for use

The source-price mismatch in the old cap-ten summary is resolved by the actual
eta-tight package and its physical one-row transport. The reusable original
cap-ten statement has no payer-activity restriction. Original no-K4 must still be
supplied by its independent actual-source proof; its record should not be
replaced by a claim that the eta theorem alone proves it.

The old union-cap-19 ledger separately assumed at least three active rows.
The twenty-edge proof instead attaches a separate two-active argument before using any external sparse payer. A lower-price-to-upper-price graph transfer is not assumed.

## 9. Independent check of the new two-active equality bridge

The [two-active equality argument](geometry-audit.md) makes the following checks explicit:

* With two active books and union size twenty, cap ten forces two disjoint
  ten-edge books. Every ordinary component of either designated source is
  independent in that designated row's book. This includes an exact continuing
  pair because its actual outside owner is the other active row.
* The three nested-star ten-edge types are exhaustive. The universal-apex type
  has no eligible component for its top good. The degree-seven type forces its
  unique nonmate into an actual outside bank and reduces to the degree-six/five
  type; the stated two-pair recut then increases the continuing active receipt.
* For the degree-six/five type the complete source table is forced by the
  nonneighbours of its two native goods. The argument excluding a top-plus-
  isolate bank uses the second row's separate source only to exclude two
  natives both isolated in the first row. It does not identify the two sources'
  inactive owners, free goods, or exact maximizing packets.
* The remaining second-native-plus-top-only banks yield the displayed canonical
  form. In its degree-one case, exchanging the names of the active rows really
  has the required effect: the old second row becomes the first, and the old
  first row has the new top-isolate/second/top-only roles claimed in the proof.
* Every pair in the canonical four-set of common leaves is globally unpaid.
  In the pool-triple terminal, the new second active pair is its actual top
  pair and therefore preserves the old inactive quartet-head guards. In the
  pool-quartet terminal, appending gives either a complete map or a literal
  triple-head veto by exactly one of the three outside rows. All three possible
  vetoer identities are covered. The recut retaining the old inactive triple
  increases both active receipts; the other two recuts expose only atomic or
  globally unpaid pair heads.

Accordingly this new result supplies the exact two-active, twenty-key bridge
needed by Worksheet 11 once original no-K4 and the cap audited here have been
attached. It does not assert a universal third-active theorem at other counts.
