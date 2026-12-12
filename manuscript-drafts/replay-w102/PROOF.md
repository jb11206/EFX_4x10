# Worksheet 102: thirteen paid pairs and a cover of size two

**Theorem.** At the genuine selected positive generic common-favourite bad
profile in the original [worksheet](README.md), there cannot be exactly
thirteen funded ordinary physical pairs, exactly two pair-active rows, a
physical triangle, and minimum physical vertex-cover size two. Every input
in this leaf yields a complete literal EFX allocation or a true four-funded
literal EFX partial, contradicting the original inlet. The latter is a
permitted exit because funded-seed completion is a separate established
part of the project.

This proof retains the actual favourite prices, all ten distinct physical
goods, every labelled pair payer and every literal deletion. The genuine
sources are used at their original prices; independently appointed sources
are never assumed to have the same continuing inactive owner, bare holder,
bank or free good. No padded-room funding assumption is added.

Sections 1–10 give the reduction to five signed records. Section 11 excludes the disjoint-native record; Section 12 excludes the other four by a common actual-source exchange. The conclusion concerns this worksheet only.

## 1. Statement, notation, and the precise inlet

There are four labelled agents and ten distinct physical goods. The actual
common favourite is `h`; the ordinary inventory is `I`, of size nine.
Valuations are positive additive valuations at the stipulated generic
counterexample profile. Write

\[
 f_i=v_i(h),\qquad m_i=\max_{x\in I}v_i(x),\qquad f_i>m_i.
\]

A pair is **paid by i** when its value is at least `f_i`. An unpaid pair
has value strictly below `f_i`. Exactly two agents, denoted A and B, pay
any ordinary pair. The other two agents are called inactive. The union E
of the two actual paid-pair books has thirteen edges, contains a physical
triangle, and has minimum physical vertex cover two.

We argue at the genuine bad inlet specified above: there is
neither a complete literal EFX allocation nor a partial literal EFX
allocation funding all four recipients at their own actual markers.
For each designated active agent i separately there is an attained
one-free source with:

* i holding an ordinary room U of value `eta_i`, with
  `m_i < eta_i < f_i`;
* one different agent holding **bare h**;
* two other agents holding genuinely funded ordinary rooms;
* exactly one ordinary good free; and
* literal EFX at these same prices.

The eligible maximum `eta_i` is a maximum over genuine eligible partial
allocations, not just over maps having one free good. Thus a literal EFX
map with i strictly better, one different bare-h holder and two funded
ordinary continuers is impossible: it either exceeds the deficient
maximum or already funds all four. This is exactly the attained-source
interface used below. No padded-room funding sign is assumed.

When using the flexible-bank lemma, fix the actual maximizing physical
room U and select, among its finitely many one-free source maps, one
maximizing the sum of the three other agents' actual receipts. Make this
selection **before** classifying its rooms. A different selected source
can have different physical continuing owners and banks. Every later
source classification is applied afresh to the selected source.

For any physical packet R, a literal head means `R` with one actual
member deleted. We check every such deletion. A marker-funded observer
buys every ordinary singleton; an inactive marker-funded observer buys
every ordinary pair. A bare favourite has only the empty head. These
simple observations will be used explicitly in the allocation checks.

The common source is supplied by [Worksheet 3](../replay-w3-complete/W3.tar.xz). In the archive, see `PROOF.md`, “Exactly what the later graph split receives”. The same selected prices apply to every nomination, but not necessarily the same rooms or owners. The full eligible family is essential: it is not restricted to one spare good.

## 2. Exactly three physical graphs

Fix a two-cover `{a,b}` and put `F=I\{a,b}`, so `|F|=7`.
Every physical pair in F is unpaid at every agent. A triangle forces
`ab` to be paid and consists of `a,b` and a common exterior neighbour.
The other twelve edges are spokes to F.

Let c, s, and t be the numbers of exterior goods incident to both hubs,
one hub, and neither hub. Then

\[
2c+s=12,\qquad c+s+t=7,
\]

so `s+2t=2`. Up to interchanging the hubs there are exactly these graphs:

| Shape name | Common neighbours | Private neighbours | Isolates |
|---|---:|---|---:|
| unbalanced / `same_private` | 5 | 2 at a | 0 |
| balanced / `split_private` | 5 | 1 at each hub | 0 |
| isolated / `isolate` | 6 | none | 1 |

This is a classification of physical support only. No actual source or
numerical price witness is inferred from it.

For a fixed agent the two spoke-neighbour sets are nested: if
`v_i(a)>=v_i(b)`, every i-paid `bx` gives i-paid `ax`.
We will repeatedly use the equivalent fact that the two sets of unpaid
exterior mates are nested in the opposite order.

## 3. Two-agent completion preserving both old receipts

We use the following positive-additive lemma, proved here to make the
source-width elimination independent of a numerical routine.

**Lemma.** Every partial literal EFX allocation to two positive-additive
agents can be completed while weakly increasing each old recipient's
value.

**Proof.** Among all partial EFX maps retaining the two old floors,
maximize the sum of their own values. Suppose a good c is still free;
write the current rooms as `X_1,X_2`.

Both agents cannot strictly envy the other's whole room: exchanging
the rooms would improve both and give envy-freeness. For either i,
choose an inclusion-minimal subset K of `X_i+c` that strictly exceeds
one of the two current receipts at that agent's row. Such a subset
exists because `X_i+c` strictly improves i. Every proper subset of K,
and in particular every literal head, is affordable from **both** old
receipts, by inclusion-minimality.

If agent 1 strictly envies `X_2`, agent 2 does not strictly envy `X_1`.
Choose K inside `X_1+c`. If 1 prefers K to `X_1`, give 1 K and retain
2's room; this is EFX and improves the sum. Otherwise 2 strictly
prefers K to `X_2`. Give 2 K and 1 `X_2`. Both improve; 1 buys every
K-head from its improved receipt, while 2's improved K buys the old
`X_2` even whole. The symmetric envy case is identical.

It remains that neither agent envies the other's whole. Choose the
corresponding minimal `K_i` inside each `X_i+c`. If its owner prefers
`K_i`, retain the other room and improve that owner as above. Otherwise
only the peer strictly prefers it. It must contain c: no subset of
`X_i` improves either agent when neither envies the other's whole.
Write `K_i=T_i+c` and `X_i=T_i+B_i`. For distinct i,j,

\[
v_i(T_i+c)\le v_i(X_i)<v_i(T_j+c),\qquad
v_i(T_j+B_j)\le v_i(X_i)<v_i(T_j+c).
\]

Therefore `v_i(T_j)>v_i(T_i)` and `v_i(B_i)>=v_i(c)>v_i(B_j)`.
The disjoint allocation giving i `T_j+B_i` strictly improves both
agents, and each strictly prefers its new room to the entire rival
room. It is envy-free, contradicting maximality. Thus no good was
free. All comparisons involved actual physical subsets. QED.

This argument proves the two-agent retaining lemma used in this worksheet.
Its use here requires only positive additive prices, which the inlet supplies.

## 4. The genuine two-active source has only two widths

Designate A, let U be its deficient room, let z be the free good, and
write `S=U+z`.

### 4.1 B is a genuine ordinary continuer

If both ordinary continuers were inactive, their funded rooms would
each have at least three goods. U has at least two goods because
`eta_A>m_A`, so the widths must be `2,3,3`, and B must hold bare h.
Append z to U. The two inactive continuers buy all new pair-heads.
If B also buys them, this is complete EFX. If B strictly objects to a
head E, assign B that actual pair, A bare h, and retain the two funded
tripods. B improves beyond h and retains all old tripod-head budgets;
A improves beyond its deficient receipt; every new pair-head is a
singleton. This is four-funded literal EFX. Both possibilities are
forbidden. Hence B is an ordinary continuer.

Denote its old room by V. Write K:T for the other, inactive ordinary
continuer and D:h for the inactive bare holder. Cardinality initially
gives

\[
(|S|,|V|,|T|)\in\{(3,3,3),(3,2,4),(4,2,3)\}.
\]

### 4.2 The width `(3,2,4)` is impossible

Apply the preceding two-agent lemma to A's old pair, B's old pair,
and z, a five-good inventory. Both resulting receipts retain their
old values, each strictly above its owner's ordinary singleton
maximum. Thus each new room has at least two goods, and their sizes
are two and three. The two inactive observers K and D buy every new
head, whose size is at most two, from their old funded receipts.
A and B retain their old T-head comparisons because their utilities
do not decrease. Their mutual comparisons are EFX by construction.
The h-head is empty. This is a complete literal EFX allocation.

Consequently every actual designated source has

\[
\boxed{(|S|,|V|,|T|)=(3,3,3)\quad\text{or}\quad(4,2,3).}
\]

This width elimination is count-independent. In both cases T is an
actual funded inactive tripod.

### 4.3 Personal pair-coldness and the real retained bank

S contains no A-paid pair. If it contained one, give that pair to A
and retain V,T,h. A improves to its marker and therefore buys every
old rival head; the three unchanged funded rows buy the new singleton
heads. This is four-funded literal EFX.

Every pair in T is an actual old head and costs at most `eta_A<f_A`.
Thus T is A-independent. If V is a tripod it is A-independent too.
These are personal statements, not global coldness of S or T.

If V is a pair, it is a genuine B-paid bank that buys the old T-heads.
If V is a tripod, append z to U. The inactive K and D buy all new
pair-heads, so B must strictly object to some pair E in S. Then E
is B-paid, disjoint from T, and is worth more to B than its old
funded V, so E buys every old T-head.

For either bank E, no A-paid pair Q can avoid both E and T. Otherwise
the map

\[
A:Q,\quad B:E,\quad K:T,\quad D:h
\]

funds all four. A buys T-heads by improving beyond its old receipt;
B buys them by the stated bank budget; D bought those same heads in
the old source. The new pair-heads are singletons. This proves the
retained-bank guard at actual prices.

Deleting E from the A graph leaves independent sets T and its
four-good complement. A triangle-free additive threshold graph has
no two disjoint edges: a greatest-valued endpoint of two paid
disjoint edges, together with the other edge, forms a paid triangle
by replacement. A triangle-free pairwise-intersecting graph is a
star or empty. Hence deleting one actual B bank leaves at most four
A spokes. Reverse the statement using B's **independently** appointed
source. This proves the retained-bank restriction here, without any six-edge hypothesis.

## 5. An inactive funded exterior triple confines an active book

**Reserve lemma.** If an inactive agent funds a three-set X in F,
then at least one active agent has no paid spoke whose exterior mate
lies in `F\X`.

**Proof.** There are four exterior goods outside X and at least six
physical spokes there, since only two of all fourteen spokes are
missing. If both active spoke books were nonempty there, they would
have disjoint differently authored spokes. To see this elementary
fact, suppose every edge of one nonempty book meets every edge of
the other. If the union has no disjoint pair, it is a bipartite star
and has at most four edges. Otherwise two disjoint edges belong
exclusively to the same book. The other book is confined to their
two cross-spokes. If both cross-spokes occur, the union has at most
four edges. If exactly one occurs, the entire union meets that edge,
and at most five spokes of `K_{2,4}` do so. Either conclusion
contradicts the at-least-six count.

Give the differently authored disjoint spokes to A and B, X to its
actual inactive payer, and bare h to the remaining agent. Every room
is funded. X's heads are exterior pairs, globally below every marker;
the spoke heads are ordinary singletons. This is literal EFX and
four-funded, a contradiction. QED.

In particular, if **each** active row has at least four distinct
exterior mates, then every exterior triple is cold at each inactive
row. The more local version is often stronger: a particular real B
bank outside X and four or more distinct A mates already exclude
inactive funding of X.

## 6. The actual core-bank lemma and its source licence

The following precisely scoped count-free hand theorem is reused from
[the flexible-bank lemma](FLEXIBLE-BANK.md).

Let a source be `A:U, B:P, K:T, D:h`, with free z, where P is an
actual B-funded pair, U and T are trios, and `L=I\P` is globally
pair-cold. Suppose the actual eligible maximum and fixed-U secondary
from Section 1 hold. If, for every `x in L`, A funds some pair inside
`P+x`, the source is impossible. A cofunded P is sufficient.

Here is the mechanism and the exact uses of its hypotheses. Two
disjoint funded L-trios held by distinct agents other than A would
give four funds: the remaining good of L together with P supplies
A's genuine flexible pair, and the fourth row receives h. All heads
are cold L-pairs or singletons. Call this the clash exit.

Set `S=U+z`. Maximality of A forces z to be no dearer to A than any
member of U, since exchanging a member for z creates only globally
cold pair-heads. Thus A buys every S-head even whole from `eta_A`.
Appending z to A can only be vetoed by K: a B or D veto gives a
funded S-trio disjoint from K's T and therefore a clash. K must
strictly prefer a head `z+M`, M a pair of U, to its funded T.

K cannot fund U. If it did, append z to T. A B or D veto of any
head X would clash with K:U. An A veto would give the improved
eligible map `A:X, K:U, B:P, D:h`; A buys U-heads from its gain
over its own old U, and all other new heads are cold pairs. If
there were no veto, appending would already complete. Thus K(U)
is below its marker, justifying that its preceding strict veto
indeed used z.

A buys every head of `T+z`. If A strictly preferred T to U, give
A:T and K:`z+M`, retaining P,h. If A instead preferred `z+N`,
N a pair of T, let y be `U\M` and give A:`y+N`, K:`z+M`.
Since A(y)>=A(z), A strictly improves. In both cases A buys K's
room even whole from the S-head bound; all other heads are cold
pairs or singleton bank heads. These would be eligible improvements
or four funds.

The fixed-U secondary now forces every T-member to be at least as
dear to K as z. Otherwise replacing it by z increases the actual
continuing receipt, while A buys the changed room even whole by
the previous paragraph and the other funded rows buy its pair-heads.
Finally append z to T. A cannot veto. A B or D veto of T clashes
with K:`z+M`. A veto of `z+N` clashes instead with K:`y+M`, where
y is the remaining T-good: K(y)>=K(z), so this new K trio still
strictly exceeds funded T. There is no remaining veto and no
source can persist.

This verifies the reused theorem's actual-price, ordinary-room,
cash-floor, flexible-pair and secondary hypotheses. It does not
identify independently appointed sources. In our applications
`P=ab` and `L=F`; the count-free statement is reused, not an
eight-edge catalogue conclusion.

## 7. A personal hub degree of at least seven is an exit

**Proposition.** The assigned bad leaf cannot have an active agent
A whose actual paid graph has a vertex of degree at least seven.

Only a hub can have this degree. Call it a. It has at most one
A-nonneighbour among the other eight ordinary goods. It cannot lie
in any A-independent room of size at least three. In A's genuine
source, Sections 4.2–4.3 therefore force the width `(4,2,3)` and
the actual B bank `V={a,x}`.

If `x=b`, apply Section 6. The flexible condition holds if A funds
ab; if A does not, b is its only possible nonneighbour, and every
`a+y` with y exterior is A-paid. All other bank-lemma premises are
exactly the selected source and globally pair-cold F.

Now x is exterior. T cannot be exterior: A has at least six distinct
exterior mates, and B's actual `a+x` bank is disjoint from T, so
the reserve lemma excludes the inactive funded T. Thus T contains
b and S is an exterior four-set.

No inactive agent funds any triple X in S. The same reserve lemma
applies, with B's bank outside X and A's at least six mates. Hence
only B can veto a new head after appending the actual spare to U.
If it vetoes `X=S\{g}`, then

\[
v_B(X)>v_B(V)\ge f_B,
\]

so X buys the old T-heads at B. Among the three available goods
`{a,x,g}` there is an A-paid pair Q: a has at most one nonneighbour.
Give `A:Q, B:X, K:T, D:h`.

All four fund. A's funding preserves its old T-head budgets; B's
strict gain preserves its old T-head budgets; D retains its old
T-head budgets. X's heads are exterior pairs, Q's heads are
singletons, and h's head is empty. The allocation is literal EFX.
If B has no veto, the append itself completes. This proves the
proposition without any padded-room funding sign.

Notice that the proposition concerns a **personal** degree, not
the degree in the aggregate graph. The aggregate hubs already have
large degrees in all three shapes; confusing these notions would
give a false whole-leaf proof.

**Full-author corollary.** If one row pays the whole physical graph,
the balanced shape is impossible by nested spoke books. In the
unbalanced shape that row has a degree-eight hub, and in the isolated
shape it has degree-seven hubs. Thus every full-author input is
already excluded by this proposition. The census's separate full-author
filter is redundant with these proved facts.

## 8. Four paid spokes at each hub in one row are an exit

**Proposition.** A bad input cannot have an active row A paying at
least four spokes at each hub.

A funds ab: two disjoint funded hub-spokes sum to at least twice
the marker, while their exterior pair is below the marker.
Let `C_a,C_b` be its sets of cold exterior mates at the two hubs.
They are nested and each has size at most three.

Take A's selected source. Its inactive funded tripod T must contain
a hub. If T were exterior and V a bank-spoke, the reserve lemma
would contradict the actual outside B spoke and A's at least four
mates. If V were a tripod, append to A's old pair: B's actual veto
pair in S is a spoke outside T, because S cannot contain A-paid ab;
the same reserve contradiction follows. If V were ab, Section 6
would apply, since A cofunds it and its complement is F.

Write `T={b,p,q}`. If V were a tripod, S would be another tripod;
the other hub a would lie in one of them with two A-cold mates
disjoint from p,q. The larger of the nested cold-mate sets would
then contain at least four goods, impossible. Thus V is a genuine
pair, and it must contain the remaining hub because no exterior
pair is paid. Write `V={a,x}` and `S=F\{p,q,x}`.

Every inactive row prices every S-triple below its marker: B's
bank-spoke lies outside it and A has at least four distinct mates,
so the reserve lemma applies. Appending the spare can therefore
only be vetoed by B. Suppose it vetoes `X=S\{g}`. X strictly
improves B's funded bank and buys the old T-heads.

If A cofunds V, give A V and B X, retaining T,h. Otherwise
`x in C_a` and `p,q in C_b`. The larger nested cold set contains
the three distinct goods p,q,x and has size at most three; it is
exactly that set. Thus A funds `a+g`. Give A that pair and B X,
retaining T,h. In either map all four fund, A and B retain their
T-head budgets by improvement, X exposes globally cold exterior
pairs, and the new pair exposes singleton heads. No veto can
survive. The append otherwise completes EFX. QED.

## 9. A three-spoke lower hub when both mate books have size at least four

After Sections 7–8, an ab-paying row has exterior heights at most
`(5,3)`. Consider an active row A with lower height exactly three
and upper height four or five. Assume also that both active rows
have at least four distinct exterior mates. We now exclude this
whole sector.

Let L be A's three paid mates at its lower-priced hub. Every member
of L is strictly more valuable at A than every other exterior good:
subtract the same hub price from the paid versus unpaid comparisons.
The larger cold-mate set is `F\L`, of size four. A pays ab.

By the reserve lemma every exterior triple is cold at both inactive
rows, so every inactive source tripod contains a hub. In A's source:

* If V is a tripod, appending to the old A pair forces a B-paid pair
  in S. Hence S contains a hub. T cannot contain both hubs, because
  that would leave S without one. Thus T contains the other hub
  and V is exterior.
  The two disjoint A-independent hub-tripods use four distinct cold
  mates. They exhaust `F\L`, so `V=L`. B's actual veto pair E in S
  strictly improves its old funded V and buys T-heads. If A valued
  V above `eta_A`, the map `A:V, B:E, K:T, D:h` would be an eligible
  improvement or four funds. A buys its new singleton rival heads
  from its old singleton floor and buys T-heads by improvement;
  V's exterior pair-heads are globally cold. Therefore
  `v_A(L)=v_A(V)<=eta_A<f_A`.
* If V is a pair, it must be a spoke `a+x`, with T at the other hub
  and S an exterior four-set. Inactive rows cannot veto its triple
  heads. B must veto some head X. If A cofunded V, giving V to A
  and X to B would yield four funds with T,h retained. Thus x is
  A-cold at its bank hub. Together with T's two exterior mates,
  these three outside-S mates all lie in the larger cold set
  `F\L`. Hence S contains L and one additional cold mate c.
  A's free good is no dearer than any member of its old U:
  otherwise exchange it into U, whose exterior pair-heads are
  globally cold, and strictly improve the eligible maximum.
  Every L-member is dearer than c, so the free good is c and
  `U=L`. Again `v_A(L)=eta_A<f_A`.

Consequently **every** exterior triple is cold at A, since L is its
three most expensive exterior goods.

Now take B's separate appointed source. Its inactive tripod contains
a hub. If the A continuer has a tripod, appending to B's old pair
forces an A-paid pair in padded S, so S contains the other hub and
A's funded old tripod is exterior. This contradicts the preceding
paragraph. If the A continuer has a pair, it must contain one hub,
T the other, and S is an exterior four-set. Inactive rows cannot
veto its new heads; A must veto an exterior triple from its funded
old pair, again contradicting coldness at A. A T containing both
hubs is also impossible in these cases: it leaves either S without
a hub in the tripod case or no paid pair for the continuer.

The sources were used independently, through actual inequalities
in the same price rows. No common physical continuing owner was
assumed. This proves the proposition.

## 10. Exhaustive finite support reduction and literal-source dispatch

The preceding hand results have finite structural consequences.
For each of the three physical graphs, every actual personal book
is among the threshold books enumerated in
[`residual-census/residual_census.py`](residual-census/residual_census.py):

1. If ab is paid, choose an orientation of the two hubs and nested
   exterior neighbour sets.
2. If ab is unpaid, no triangle or disjoint pair can occur at that
   row, so its nonempty book is a hub-centred star or an
   exterior-centred one- or two-spoke star.

Only pairs of books with the exact thirteen-edge union are retained.
The actual physical automorphism group and interchange of the two
active labels remove duplicate representations. The census includes
an independent threshold-graph check and an explicit automorphism
check; the source checker also uses two independent implementations.
No book surviving this enumeration is asserted price-feasible.

After the reciprocal retained-bank guard and the hand propositions,
the exact numbers of remaining author orbits are

| Physical shape | After Sections 7–8 | After Section 9 |
|---|---:|---:|
| unbalanced | 64 | 18 |
| balanced | 22 | 10 |
| isolated | 31 | 13 |
| total | 117 | 41 |

For each of these 41 records, enumerate all genuine-source candidate
partitions in each independently designated orientation, with widths
`(S,V,T)=(3,3,3)` or `(4,2,3)`, the personal independence tests in
Section 4, actual B-payment of a pair bank, and the precisely licensed
flexible-core-bank exit. Apply only the sound ordinal comparisons
and explicit literal allocations proved in
[FINITE-DISPATCH.md](FINITE-DISPATCH.md).

The finite dispatch removes every unbalanced and balanced record,
and leaves five isolated records. The remaining records and all
their remaining physical source candidates are written out in
[`dispatch_residuals.json`](residual-census/dispatch_residuals.json).
Two independently implemented dispatchers agree on the **sets** of
remaining candidates, not just their counts. See the executable
local replay instructions in
[`residual-census/README.md`](residual-census/README.md).

This finite result is the intermediate reduction used here. Sections 11–12
exclude all five surviving records at the same actual prices. A source
candidate is only a necessary record, not a price witness or an EFX
counterexample. The frozen catalogue and dispatcher are not altered by
the final hand closures.


## 11. The disjoint-native residual `isolate-004`

### 11.1 Exact book and inactive exterior triples

Write

\[
 X=\{c3,c4,c5\},\qquad Y=\{c0,c1,c2\},\qquad q=c6.
\]

The ordinary inventory is the disjoint union `{a,b}+X+Y+{q}`. A pays
exactly `ab` and both hub spokes to every member of X. B pays exactly
`ab` and both hub spokes to every member of Y. Both other rows are
inactive. All exterior pairs, in `F=X+Y+{q}`, are cold at every row.

At A, every X-member is strictly dearer than every member of `Y+{q}`:
compare its paid spoke at a with the other good's unpaid spoke at a and
subtract the same a-price. At B, every Y-member is similarly dearer than
every member of `X+{q}`. Thus X and Y are the respective three dearest
exterior sets, as a consequence of the actual signed books.

Section 5's reserve lemma says an inactive-funded exterior triple must
contain the entire mate book of one active row. Consequently it must be
**exactly X or exactly Y**. Every other exterior triple is cold at each
inactive row.

One inactive row cannot fund both X and Y. Choose `x in X` and `y in Y`.
The two mixed physical triples

\[
 (X\setminus\{x\})\cup\{y\},\qquad
 (Y\setminus\{y\})\cup\{x\}
\]

are each cold at that row, yet their total price equals `v_i(X)+v_i(Y)`.
It cannot be both strictly less than and at least `2f_i`.

Different inactive rows K,L cannot fund X,Y respectively either. The
partial allocation

\[
 A:\{a,b\},\quad B:\{h\},\quad K:X,\quad L:Y
\]

would fund all four. Its trio heads are globally cold exterior pairs,
its core-pair heads are ordinary singletons below each favourite, and
bare h has only the empty head. Every literal deletion is therefore
bought by each funded observer. The unused physical q is allowed in a
four-funded partial. We have proved:

> There cannot be both an inactive payer of X and an inactive payer of Y,
> whether those two actual payer labels coincide or differ.

### 11.2 The exact two source families

Use A's actual source notation `A:U, B:V, K:T, D:h`, with free z and
`S=U+z`. The frozen dispatch leaves precisely the following families.
The reverse nomination uses the same table with A,B and X,Y interchanged;
no inactive owners are identified between the nominations.

| Type | Actual inactive funded T | Padded deficient S | Actual other-active V |
|---|---|---|---|
| E | X | One hub and two or three members of `Y+{q}` | The other hub and the remaining members of `Y+{q}` |
| H | One hub and two members of `Y+{q}` | `X+{c}`, with `c in Y+{q}` | The other hub and one member of Y |

Type E has twelve width-`(3,3,3)` charts (two hub choices and six choices
of two foreign exterior members in S), and six width-`(4,2,3)` charts
(two hub choices and three Y-mates of V). Type H has eighteen charts:
choose T's hub, V's Y-mate, then two of the other three foreign exterior
goods for T. These disjoint families equal **all 36** saved charts in
each nominated orientation. The exact set equality, signed books and
physical partitions are independently reproduced by
[`isolated_source_types.py`](residual-census/isolated_source_types.py).

In an H source, the old maximizing physical room is X and the actual
spare is c. If instead some `x in X` were free, U would contain c.
Replacing c by x would strictly increase A's receipt. The new room would
still be an exterior trio, whose every literal head is a globally cold
exterior pair. All unchanged peers are funded and buy those heads;
A's gain preserves every old rival-head comparison. This would be an
eligible improvement (or four funds), contrary to the actual maximum.
Thus

\[
 U=X,\qquad z=c,\qquad v_A(X)=\eta_A<f_A
 \quad\text{in an A-nominated H source}.
\]

The reverse statement gives `v_B(Y)=eta_B<f_B` in a B-nominated H source.

### 11.3 Two E sources

The A-nominated E source provides an actual inactive payer of X. The
separate B-nominated E source provides an actual inactive payer of Y.
Section 11.1 excludes both possible relations between their actual
inactive owner labels. Thus E/E is impossible.

### 11.4 One H source and one E source

Suppose A's source is H and B's is E; the reverse order is symmetric.
A's actual maximizing room is X, while B's E source supplies some
actual inactive row K funding Y. Let D be the other inactive row.
Form the physical one-free allocation

\[
 A:X,\quad B:\{a,b\},\quad K:Y,\quad D:\{h\},
 \qquad q\text{ free}.
\]

It is literal EFX. A buys both core singleton heads because
`v_A(X)=eta_A>m_A`, and buys every Y-pair head because each X-member is
dearer than each Y-member. B,K,D fund their receipts and therefore buy
every globally cold exterior pair head and every ordinary singleton
head. Deleting bare h leaves the empty head.

Append q to A. K cannot veto any new triple head: the three heads
containing q are mixed and cold, while X is cold at K because K already
funds Y and no inactive row funds both native triples. If no other row
vetoes, this is complete literal EFX; the recipient A only improves.

If B strictly vetoes a literal head `Z subset X+{q}`, use

\[
 A:\{a,b\},\quad B:Z,\quad K:Y,\quad D:\{h\}.
\]

Here `v_B(Z)>v_B(ab)>=f_B`. If D strictly vetoes such a head, use

\[
 A:\{a,b\},\quad B:\{h\},\quad K:Y,\quad D:Z,
\]

where `v_D(Z)>f_D`. Each map is physically disjoint and funds every
recipient. Every nonempty literal head is an exterior pair or an ordinary
singleton, so all four funded observers buy every head. Either veto
therefore gives forbidden four-funded literal EFX. There is no remaining
append obstruction. This closes H/E and, by label symmetry, E/H.

The construction uses the actual funding of Y from one source and the
actual physical maximizer X from the other. It assumes no equality of
continuing owners. No additional secondary-selection premise is used.

### 11.5 Two H sources

Both native exterior triples are now cold at their active owners:
`v_A(X)<f_A` and `v_B(Y)<f_B`. Because each is the respective dearest
exterior triple, **every** exterior triple is cold at both active rows.

Retain the actual A source

\[
 A:X,\quad B:V,\quad K:T,\quad D:\{h\},
 \qquad c\text{ free}.
\]

The bare inactive D cannot fund X. If it did, the map

\[
 A:\{h\},\quad B:V,\quad K:T,\quad D:X
\]

would fund all four. A's favourite buys T's A-cold pair heads (from the
original source), V's singleton heads, and X's exterior pair heads.
B retains its true old T-head budget and buys X-heads from funding.
K,D are inactive and funded, so they buy every ordinary pair and every
singleton bank head. Bare h has the empty head. All packets are disjoint,
so this would indeed be four-funded literal EFX. Hence `v_D(X)<f_D`.

Append c to A's X. B buys every new head because all are exterior
triples, hence B-cold, and its actual V is funded. Both inactive rows
buy the mixed heads by Section 11.1. D also buys the remaining head X
by the preceding paragraph. The sole possible failure of complete EFX
is therefore K's literal deletion of c, exposing X. Since completion
is forbidden, this failure must occur:

\[
 v_K(X)>v_K(T)\ge f_K.
\]

Thus an actual inactive row funds X. The symmetric argument, using B's
**independently** appointed H source, produces an actual inactive payer
of Y. Section 11.1 excludes those two funding facts whether the payer
labels are equal or distinct. This closes H/H.

The source-type pairs E/E, H/E, E/H and H/H are exhaustive. Hence the
whole signed record `isolate-004` is excluded, including all 72 of its
oriented source charts.

## 12. One actual-source exchange closes all four thin records

### 12.1 Exact chart extraction and paid comparisons

The four remaining records are `isolate-010`, `isolate-011`,
`isolate-012` and `isolate-013`. Their full edge lists remain unchanged
in the frozen JSON. We need only the A-nominated charts, since a genuine
A source exists separately at every input. There is no need to identify
or even select B's source for this proof.

Write `u=c0`, `q=c6`. Every surviving A-nominated chart has

\[
 S=\{b,r,s\},\quad T=\{a,u,q\},\quad
 V=\{v,p_1,p_2\},
\]

where V is entirely exterior, `r,s` are distinct, and the three packets
partition I. The exact allowed chart families are:

| Signed record | v | Allowed two-set `{r,s}` | Number of A charts |
|---|---|---|---:|
| isolate-010 | c5 | Any two members of `{c1,c2,c3,c4}` | 6 |
| isolate-011 | c5 | Any two members of `{c1,c2,c3,c4}` | 6 |
| isolate-012 | c4 | Any two members of `{c1,c2,c3}` | 3 |
| isolate-013 | c4 | Any two members of `{c1,c2,c3}` | 3 |

In every line, the **actual** books satisfy

\[
 \{b,v\}\in E_A,\qquad \{b,v\}\notin E_B,\qquad
 \{b,r\},\{b,s\}\in E_B.
\]

Every exterior pair is cold in both rows and at both inactive rows.
These are checked properties of the exact signed records, not new price
hypotheses. The full source lists and both choices of an actual old-pair
member are checked by
[`thin_source_join.py`](residual-census/thin_source_join.py).

At A, comparing the paid pair `b+v` with the cold exterior pairs `r+v`
and `s+v` gives

\[
 v_A(b)>v_A(r),\qquad v_A(b)>v_A(s).
\]

At B, comparing its paid pairs `b+r,b+s` with its cold pair `b+v` gives

\[
 v_B(r)>v_B(v),\qquad v_B(s)>v_B(v).
\]

All four inequalities are obtained by subtracting one common physical
atom from a paid/cold comparison at the same original favourite price.

### 12.2 The actual old deficient pair must contain b

The actual source is

\[
 A:U,\quad B:V,\quad K:T,\quad D:\{h\},
 \qquad g\text{ free},\qquad U\cup\{g\}=S.
\]

It has `|U|=2` and `v_A(U)=eta_A`, the genuine eligible maximum.
If b were the free good, U would be `{r,s}`. Replacing either member
of U by the dearer b would strictly improve A. The other three rows
retain their funded rooms and buy both new singleton heads. A's gain
preserves every old rival-head comparison. This is an eligible improvement
or four-funded partial, contradicting the unchanged inlet.

Therefore `U={b,t}` for one actual `t in {r,s}`, and g is the other
member. This conclusion uses the genuine maximum; it does not rename
an independently convenient spare or assume S is funded.

### 12.3 Exchange the actual t and v

Exchange the actual good t in A's old room with the actual good v in
B's old exterior tripod. Keep the two inactive owners and rooms exactly
as in this same source:

\[
 \boxed{
 A:\{b,v\},\qquad
 B:(V\setminus\{v\})\cup\{t\},\qquad
 K:T,\qquad D:\{h\}.
 }
\]

These packets are physically disjoint. They use exactly the same nine
allocated goods as the old one-free source; the same actual good g
remains free. No physical good is copied, suppressed, merged or replaced
by a budget.

A's new pair is genuinely A-paid, so its receipt is at least `f_A` and
strictly larger than its old `eta_A<f_A`. B's new exterior tripod is
strictly better than its actual old funded V, because `v_B(t)>v_B(v)`.
K and D retain their genuine funded receipts. Thus all four are funded.

Here are all literal EFX comparisons after the exchange:

* A buys every head of B's new exterior tripod: each is a globally
  cold exterior pair, and A is funded. A buys every old head of the
  unchanged T because its receipt improved beyond the old deficient
  room that already paid those exact heads.
* B buys both singleton heads of A's new pair from its funded receipt.
  B buys every head of the unchanged T from its **strict improvement
  over the actual old V**, which bought those same heads. No old-room
  budget is replaced by a bare-marker estimate.
* K and D are funded inactive rows. Every ordinary rival head is a
  pair or a singleton, so their pair-inactivity and favourite floors
  buy every such head, including D's comparisons with K's T.
* Deleting the sole actual h leaves the empty head, affordable to
  every recipient.

These exhaust all observer/deletion choices. The exchange is a true
four-funded literal EFX partial at the original prices, contradicting
badness. The same proof applies to either possible actual t and every
chart in all four signed records. This closes all four thin books.

The common exchange above is the proof used for whole-leaf closure.

## 13. Whole original leaf closure, dependencies, and exact replay

Every original input has one of the three physical graphs of Section 2.
The actual-price hand reductions and exhaustive signed-source dispatch
in Sections 3–10 cover every such input and leave exactly five records.
Section 11 excludes `isolate-004`. Section 12 excludes all the other
four. Consequently the original leaf has no surviving genuine bad input.
There is no remaining analytical case or conditional source sector in
worksheet 102.

The complete reduction-and-closure chain is:

| Stage | Exhaustive scope | Result |
|---|---|---|
| Actual two-cover graph and personal-book enumeration | All original thirteen-pair inputs | 1,124 author orbits on three physical graphs |
| Retained-bank and hand restrictions | All 1,124 author orbits | 41 signed records |
| Count-free actual-source dispatch | All 41 records, both nominations | Five signed isolated records; 105 oriented charts |
| Disjoint-native proof | `isolate-004`, all 36 charts per nomination | Excluded by Section 11 |
| Common actual-pair exchange | All four thin records, all 18 A charts and either possible actual old pair | Excluded by Section 12 |

The reverse sources of the thin records need no further processing:
contradiction from the required A source alone excludes the entire
signed input. By contrast Section 11 does use two separate nominations,
and expressly treats both possible relationships of their inactive owners.

### Sources and files

The mathematical assumptions are those of [the selected source](../replay-w3-complete/W3.tar.xz). Sections 3 and 4 prove the two-agent retaining lemma and the retained-bank guard. [The flexible-bank lemma](FLEXIBLE-BANK.md) is used only with the hypotheses in Section 6. [The finite dispatch](FINITE-DISPATCH.md) gives the source-to-terminal argument used in Section 10. The links below point to the actual inputs, rather than to accounts of earlier computations.

| File | SHA-256 | Role |
|---|---|---|
| [residual_supports.json](residual-census/residual_supports.json) | `5d95027fdb80468ebac94692c7976e06d13872f78a8b1c2f8e8e9146fc28805c` | All 41 signed records, not the narrower diagnostic with 39. |
| [dispatch_residuals.json](residual-census/dispatch_residuals.json) | `0500d779eefef65ac5e84c2217399c75b07a6ad5f5a73846bfd6e775f19a7dfe` | Five records, 105 oriented charts and both complete edge lists. |
| [upstream_finite_dispatch.py](residual-census/upstream_finite_dispatch.py) | `38b8c2f63577874cbf3746fb20b90f8b115ad14789d24a212c024a18796eca71` | Byte-checked source for the operators; not an additional executable step. |

The two-agent completion lemma is reproved in Section 3. The retained-bank
guard is reproved in Section 4. The older shared-least-spoke evidence has
triangle-free hypotheses and is not imported to this triangle leaf. No
lower-marker transfer, no padded-room funding sign and no common physical
choice of the two sources is assumed. The actual old funded-room budgets
are retained wherever required. No no-individual-K4 assumption is needed.

From this worksheet folder, the complete exact local replay is:

```sh
python3 -I -S -B residual-census/residual_census.py --verify
python3 -I -S -B residual-census/signed_dispatch.py --verify
python3 -I -S -B residual-census/isolated_source_types.py
python3 -I -S -B residual-census/thin_source_join.py
```

The first two independently reconstruct and compare the complete finite
sets used in the reduction. The last two compare the written final source
families with every saved physical chart and verify the corresponding
finite paid/cold, disjointness and literal-head checks. They use exact
finite sets and integer comparisons with the Python standard library,
not floating-point feasibility or sampled prices. Their mathematical
licence is the written same-price argument above; a retained chart is
never presumed to possess a numerical price witness.
