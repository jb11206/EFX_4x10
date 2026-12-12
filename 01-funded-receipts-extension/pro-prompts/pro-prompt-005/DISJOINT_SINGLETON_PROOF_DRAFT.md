# Worksheet 5 — two disjoint paid pairs, each with its own sole payer

The conditional bank entrance of this terminal hand argument is supplied by [the original price construction](PROTECTED_BANK_SOURCE_AND_JOIN.md).

## Precise conditional theorem

There are four labelled agents A, B, C, D and ten physical goods, with a common strict favourite h. Prices are positive, additive and subset-generic. Put f_i=v_i(h). Suppose the entire funded ordinary-pair graph consists of two disjoint physical pairs e and f, with e funded only by A and f funded only by B. Thus C and D price every ordinary pair strictly below their own favourite prices. Assume there is no complete literal EFX allocation and no all-four-funded literal EFX partial allocation.

Use the two-protected-bank entrance stated in `analytical-continuation/common-two-protected-banks.md`, with C,D the protected rows. It gives a partition of the nine ordinary goods into F,J,W, after possibly exchanging C,D, with the following properties:

1. C funds both F and J. Each of C and D pays every actual deletion head of F and J from its favourite price. D does not fund either bank, although this last fact is not needed below.
2. At each i in {A,B},
   \[
   H_i(W)>\max\{v_i(F),v_i(J)\},
   \qquad H_i(S)=\max_{g\in S}v_i(S-g).
   \]
3. Up to exchanging F,J, the widths are (3,4,2) or (3,3,3).

These conditions are impossible. This rules out the disjoint sole-payer case at the actual marked source.

## Elementary facts used throughout

Both members of e are strictly more valuable to A than every ordinary good outside e. Indeed replacing an e member by an outsider at least as valuable would give a different A-funded pair. The analogous statement holds for B and f. In particular the two native marks are the top two ordinary goods in their payer's row.

A funded receipt pays every rival ordinary singleton. A funded A receipt also pays every rival pair different from e, and a funded B receipt pays every rival pair different from f. C and D pay every ordinary pair from their respective favourite floors. These observations will be applied only to actual physical heads, with the native pair's location checked explicitly.

Whenever a triple T disjoint from e and f funds either C or D, the physical partial allocation consisting of e at A, f at B, T at its true payer, and bare h at the remaining row is literal EFX and four-funded. The heads of T are pairs different from e,f; the two pairs expose only singleton heads. Thus no such T exists under the badness hypothesis.

## 1. The 3/4/2 bank shape is impossible

Write W={x,y}, with |F|=3 and |J|=4. At each of A,B the preferred member of W is strictly dearer than F whole and J whole, by the displayed head inequality.

If A prefers x and B prefers y, choose g to be an A-most-valued good of F and allocate

\[
 C:J,\qquad D:\{h\},\qquad A:\{x,g\},\qquad B:\{y\}\cup(F-g).
\]

At A, x pays J whole and the pure F pair; a mixed B head y+t is paid by x+g because x>_A y and g>=_A t. At B, y pays J whole and both singleton heads x,g of A's pair. C is funded and pairless, so pays every new head of width at most two. D pays J's actual three-good heads by the protected-bank entrance, and pays all other heads by its pair budget. Bare h exposes the empty head. This is complete EFX.

Therefore A and B have the same preferred W atom x. That atom is the unique largest ordinary singleton in both rows: it exceeds y and every atom in F and J. It must therefore belong to both native pairs e and f, contrary to their physical disjointness.

It remains to handle |F|=|J|=|W|=3.

## 2. Neither paid pair can lie inside a bank

If e were contained in F, then

\[
H_A(W)>v_A(F)\ge v_A(e)\ge f_A.
\]

An actual pair head of W would then be a second A-funded pair, distinct from e because F and W are disjoint. This contradicts the sole paid pair at A. The same argument excludes e inside J and f inside either F or J.

The following cases are exhaustive:

- Some one bank contains one endpoint of each native pair.
- Otherwise one native pair lies wholly in W. The other pair meets just one bank, or meets both banks.
- Otherwise neither native pair lies wholly in W. Since the two pairs do not meet a common bank, one joins F to W and the other joins J to W.

Two disjoint native pairs cannot both lie in the three-good W.

## 3. A bank containing one endpoint of each native pair

Write F={a,b,t}, where a belongs to e and b belongs to f. Keep C on J and D on bare h. Let a' and b' be the other native marks, which lie in J or W by Section 2.

### 3.1 Both mates are in W

Give A its native pair e, B its native pair f, and distribute the two remaining goods of F union W one to each of A,B. All three ordinary rooms have width three and are funded at their owners. A's only paid pair lies within A's own room, and B's only paid pair lies within B's own room. Every rival pair head is therefore affordable; C,D have the pair budget. This is complete EFX.

### 3.2 Exactly one mate is in W

Relabel A,B and a,b if necessary so b'=y lies in W and a' lies in J. First reserve y for B. Let x be A's favourite remaining W atom, and let z be the third W atom. Give A {a,x} and B {b,y}; distribute t,z one to each arbitrarily.

A's mark a dominates every W atom because its other native mark lies in J. Consequently

\[
v_A(a+x)\ge H_A(W)>v_A(F),v_A(J).
\]

Subtracting a from the comparison with F gives x>_A b+t. Thus A pays J whole. Every possible pair head of B's triple is also paid: a pays y or z; x pays b or t; a+x pays any pair entirely in F, and the choice of x pays every remaining W atom except y. This explicitly covers b+y, b+t, b+z, y+t and y+z.

B is funded from its native pair. Its own only paid pair f lies in B's room, while A's native pair e is split between A and C. Hence B pays every foreign pair head. C,D have their pair budgets. The allocation is complete EFX.

### 3.3 Both mates are in J

Give A its favourite W atom x, then give B its favourite W atom y among the remaining two, and let z be the spare W atom. Give A {a,x}, B {b,y}; distribute t,z one to each arbitrarily.

Both a and b dominate every W atom in their own rows. Therefore

\[
v_A(a+x)\ge H_A(W)>v_A(F),v_A(J),
\quad
v_B(b+y)\ge H_B(W)>v_B(F),v_B(J).
\]

At A, the native mark a covers b,t and every W singleton, while first pick x covers y,z. Pairs entirely within F are paid by the whole-F inequality. Thus A pays every B head and J whole.

At B, subtract b from b+y>_B F=a+b+t to get y>_B a+t. The native mark b pays x,z, and the second pick y pays z as well as a,t. These facts cover every possible A head, including a+x, t+x, x+z, a+t and a+z. B also pays J whole. C,D again use their pair budgets. This is complete EFX.

## 4. One pair lies wholly in W, and the other meets only one bank

Say e is wholly in W and f meets F but not J. Then e,f,J are disjoint and fund A,B,C. The triple J contains neither paid pair, so its pair heads are globally cold. Giving D bare h yields a four-funded literal EFX partial allocation, contradiction.

The symmetric cases are identical.

## 5. One pair lies wholly in W, and the other crosses both banks

Write

\[
 e=\{a,c\},\quad f=\{b,d\},\quad
 F=\{b\}\cup U,\quad J=\{d\}\cup V,\quad
 W=\{a,c,z\},
\]

where U,V are disjoint physical pairs. Put K=U union V.

C funds K. Indeed C funds F and J, but C(f)<f_C, so

\[
v_C(K)=v_C(F)+v_C(J)-v_C(f)>f_C.
\]

D pays every triple head of K from h. Any D-funded such triple would be the forbidden four-funded stock in the elementary facts.

B's native receipt f pays every triple head of K. For a head U+v, v in V, use

\[
v_B(U+v)\le v_B(U+b)=v_B(F)<H_B(W)\le v_B(f),
\]

because b is a B-native mark. A head V+u is treated with J and the other B-native mark d.

Try the complete allocation

\[
 C:K,\qquad A:W,\qquad B:f,\qquad D:\{h\}.
\]

C is funded and pairless. D and B have just been checked against K; they pay W's heads by their respective pair budgets. A is funded because W contains e. Thus the only possible failure is A against a physical triple head T of K.

If there is no such failure, the allocation is EFX. Otherwise let alpha be A's more valuable e atom and gamma the other. Every pure K atom costs less than gamma at A. A triple T of K consists of one full pair U or V and an atom of the other. Exchange the names F,J and b,d if necessary so T=V+u, u in U. Then

\[
v_A(V)+v_A(u)>v_A(W)
=v_A(\alpha)+v_A(\gamma)+v_A(z),
\]

and u<_A gamma, giving V>_A alpha+z. Allocate instead

\[
 A:\{\gamma\}\cup V,\qquad
 C:F=\{b\}\cup U,\qquad
 B:\{d,\alpha,z\},\qquad
 D:\{h\}.
\]

A is funded, since its new receipt strictly exceeds W. Its unique paid pair e is now split between A and B, so every foreign pair head is cold at A. C is funded and pairless; D has h and is pairless.

It remains to check B, which need not fund. Since d is native to B, d>=_B gamma, and hence

\[
v_B(d+\alpha+z)\ge v_B(W)\ge H_B(W)>v_B(F).
\]

So B pays C's room even whole. Also

\[
v_B(V)=v_B(J)-v_B(d)
<H_B(W)-v_B(d)
\le v_B(\alpha+z),
\]

again using d>=_B gamma. This pays the pure V head of A's triple. For a mixed head gamma+v, d pays gamma and alpha+z pays v. Bare h has empty head. Every actual head is paid, and the allocation is complete EFX.

## 6. The native pairs go from different banks to W

Write

\[
 F=\{a\}\cup U,\quad J=\{b\}\cup V,\quad
 W=\{x,y,z\},\quad e=\{a,x\},\quad f=\{b,y\},
\]

where U,V are physical pairs, and put K=U union V. Since C funds F,J and its pair a+b is below f_C,

\[
v_C(K)=v_C(F)+v_C(J)-v_C(a+b)>f_C.
\]

As in Section 5, D cannot fund any K triple, because that triple would coexist with the disjoint e at A and f at B as a four-funded EFX partial. Thus D:h guards every literal head of K.

A's native receipt e pays every K head of the form U+v, v in V. Its native atom a dominates v and its W-native atom x dominates the other W atoms, so

\[
v_A(U+v)\le v_A(F)<H_A(W)
=v_A(x)+\max\{v_A(y),v_A(z)\}
\le v_A(e).
\]

Similarly B's native receipt f pays every K head of the form V+u.

If A does not pay all K heads, it therefore rejects a head V+u:

\[
v_A(V+u)>v_A(e).
\]

The native atom x strictly exceeds u, so A funds x+V. Use the complete physical allocation

\[
 A:\{x\}\cup V,\qquad
 B:\{b,y,z\},\qquad
 C:F=\{a\}\cup U,\qquad
 D:\{h\}.
\]

A, B and C are funded. All ordinary rooms have width three. A's only paid pair e is split between A and C; B's only paid pair f lies within B's own room. C,D have the pair budget. Thus every foreign pair head is paid and the allocation is complete EFX.

If instead B does not pay all K heads, the symmetric complete allocation is

\[
 B:\{y\}\cup U,\qquad
 A:\{a,x,z\},\qquad
 C:J=\{b\}\cup V,\qquad
 D:\{h\}.
\]

Finally, if both native receipts pay every K head, allocate

\[
 C:K,\qquad A:\{a,x,z\},\qquad B:\{b,y\},\qquad D:\{h\}.
\]

A, B and D pay K heads by the preceding arguments. C is funded and pairless; all remaining rival heads have width at most two, and A's and B's exceptional paid pairs occur only in their respective own rooms. This is complete EFX.

All placements are exhausted. This proves the terminal theorem.

## Source and scope

The partition used here is proved at these prices in [the protected-bank source](PROTECTED_BANK_SOURCE_AND_JOIN.md).
The present exchanges use only true ordinary prices, true favourite budgets, physical disjointness, the printed bank inequalities, and absence of complete/four-funded EFX. They do not need Gamma or eta comparisons after the entrance. Four-funded partials are contradictions only because the genuine worksheet inlet excludes them, using the separately established funded-seed completion theorem.
