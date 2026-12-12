# Source interface

There are four labelled agents and ten physical goods, namely the favourite
h and nine ordinary goods I. Prices are positive and additive, with distinct
ordinary subset sums in each row, and h is strictly above every ordinary singleton.
Write f_i=v_i(h), and call a physical ordinary pair paid at i when its value
is at least f_i. Assume no complete literal EFX allocation and no literal EFX
partial allocation funding all four agents. For each nominated row W there
is a genuine source

    W:U,  J:P,  K:T,  B:{h},  free z,

which is literal EFX, uses all goods except z, funds J and K, and satisfies

    max_{x in I} v_W(x) < eta_W = v_W(U) < f_W.

The actual eta maximum bounds W in every eligible literal EFX partial whose
other three rows are funded, including partials with more than one spare.
Thus a replacement giving W more than eta_W is impossible: if W remains
deficient it violates this maximum, and if W reaches its marker it gives the
excluded four-funded partial. A one-free source may subsequently be chosen
from a finite subfamily with specified physical rooms and owners fixed, and
a secondary receipt maximum may be taken within that subfamily.

EFX throughout tests every actual one-good deletion. No padded-room funding
inequality v_W(U+z)>=f_W is an input.

## Fixed-bank seven-good lemma, with full head check

Assume the actual interface above has U and T as physical trios, P an exact
pair, and L=I\P=U disjoint-union T disjoint-union {z}. Suppose every physical
pair in L is worth at most f_i at every observer i, and both W and J pay P.
Then no such genuine bad source exists.

Before the argument, hold W:U, J:P and B:{h} fixed and choose a one-free
source maximising v_K(T). This is a finite nonempty family, containing the
given source. The later secondary exchange preserves precisely these fixed
physical rooms and actual owners.

Call two disjoint L-trios funded at two distinct agents other than W a
clash. A clash is impossible: give W its genuinely funded P, the two actual
trios to their actual funders, and bare h to the fourth row. These packets
are disjoint. Every trio head is an L-pair and costs at most the observer's
marker; every head of P is an ordinary singleton; bare h has empty head.
All four receipts are funded, so this is literal four-funded EFX.

Put S=U union {z}. For u in U, replacing u by z in W's trio exposes only
L-pair heads to the three funded observers. If v_W(z)>v_W(u), W would
strictly improve and would continue to pay all its unchanged rival heads.
The actual eta maximum excludes this. Hence v_W(z)<=v_W(u) for every u in
U. Consequently every physical three-good head of S has value at most
eta_W at W: it is U, or replaces one U good by the no-dearer z.

1. **A real veto of appending to W.** Appending z to W would be complete.
   Only the new three-good heads of S can cause failure. Neither J nor B
   can veto such a head X: a strict veto means v_i(X)>v_i(X_i)>=f_i, so X at
   that row and the disjoint old K:T would clash. Thus K strictly vetoes
   one physical head X of S from its old T.

2. **K does not fund U.** If K funded U, try appending z to K instead.
   Any vetoed head Y is a trio in T+z. A veto at J or B would clash with
   K:U. A veto at W gives the physical partial

       W:Y, K:U, J:P, B:{h}.

   W strictly improves from eta_W and therefore pays the heads of U even
   whole, and pays the atomic P heads from its old singleton floor. Every
   other observer is funded and sees only L-pair or singleton heads.
   This is an eligible W improvement or four-funded EFX, impossible.
   There is no possible veto, so the append would complete. Consequently
   v_K(U)<f_K. In step 1 the vetoed head cannot have been U; it must be
   z+M for a physical pair M contained in U, with

       v_K(z+M) > v_K(T) >= f_K.

3. **W pays every head of T+z.** If W rejects T itself, use

       W:T, K:z+M, J:P, B:{h}.

   W strictly improves and buys K's whole new trio from eta_W, because
   z+M is a head of S. All other rival heads are covered by the funded
   observers' marker floors as before. If W instead rejects z+N for a
   physical pair N contained in T, let u be the unique good in U\M and use

       W:u+N, K:z+M, J:P, B:{h}.

   The packets are physically disjoint. Since v_W(u)>=v_W(z), W strictly
   improves again; the same whole-trio and atomic head bounds apply.
   Both possibilities contradict the actual maximum (or four funding).
   These two forms exhaust all literal heads of T+z, including deletion
   of z.

4. **K's secondary maximum.** For each t in T, replacing t by z in K's
   trio is safe at W, which pays the new trio even whole by step 3. J and
   B retain funded receipts and pay its L-pair heads. If v_K(z)>v_K(t),
   K improves, stays funded, and retains all its outgoing comparisons.
   W:U, J:P and B:{h} are fixed and t is the unique new spare. This is in
   the exact secondary family and improves its objective. Therefore

       v_K(t) >= v_K(z) for every t in T.

5. **Final append.** Appending z to K must fail. W cannot veto, by step 3.
   Thus J or B strictly vetoes a trio Y in T+z and funds it. If Y=T, it
   clashes with K:z+M. Otherwise Y=z+N with N a pair in T. Let t be the
   unique good in T\N. Step 4 gives

       v_K(t+M) >= v_K(z+M) > v_K(T) >= f_K.

   The vetoer's z+N and K's t+M are disjoint L-trios and therefore clash.
   Every possibility is contradictory.
