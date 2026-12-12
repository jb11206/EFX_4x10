# Worksheet 5 — actual two-protected-row bank source

**Status:** checked written source lemma for the two-private-pair subcases of Worksheet 5. This is a same-price construction, independent of a third-active-row assertion and of any change from the upper marker to an eta-plus marker. It supplies every hypothesis used in [DISJOINT_SINGLETON_PROOF_DRAFT.md](DISJOINT_SINGLETON_PROOF_DRAFT.md).

The mixed three-agent result is used only at the input stated in §2.

## 1. The source lemma

Let the ten physical goods be a common strict favourite h and nine ordinary goods I. Values are positive, additive and ordinary-subset-generic. Write f_i=v_i(h). Suppose the two actual rows C,D satisfy

\[
v_i(\{r,s\})<f_i\qquad(i=C,D;\ r,s\in I,\ r\ne s).
\]

Assume no complete literal EFX allocation and no all-four-funded literal EFX partial allocation. Then, after possibly exchanging the names C,D, there is a physical partition

\[
I=F\sqcup J\sqcup W
\]

with the following properties.

1. C funds both F and J, and D funds neither.
2. At each i in {C,D}, every actual one-good deletion from F or J costs at most f_i.
3. At each i in {A,B},

\[
H_i(W)>\max\{v_i(F),v_i(J)\},
\qquad
H_i(X)=\max_{g\in X}v_i(X\setminus\{g\}),
\]

where the empty head value is zero.
4. Up to exchanging F and J, the physical widths are (3,3,3) or (3,4,2).

All prices and actual owner identities refer to the original marked profile.

## 2. Exact mixed-three-agent input

The only three-agent existence theorem needed below is this established result:

> With a positive additive subset-generic cutter, an arbitrary strictly monotone second valuation, and a nonnegative additive chooser on a finite inventory of at least three goods, there is a complete physical three-way allocation that is EFX for those three valuations after deletion of every actual rival good.

For the existence input see [Worksheet 3](../../../manuscript-drafts/replay-w3-complete/README.md), file `MIXED-ALTERNATIVE.md`, §1, and the mixed three-agent theorem cited there. Here the cutter is positive additive with injective subset sums, the chooser is nonnegative additive, the middle valuation is strictly increasing under proper physical inclusion, and the inventory has at least three goods. The conclusion is a physical partition paying for every literal deletion. This invocation does not require a bad-profile, protected-bank or prescribed-source premise.

Here take the cutter to be A, the chooser to be B, and the middle valuation to be

\[
u(S)=\max\{v_C(S)/f_C,\ v_D(S)/f_D\}.
\]

Because the ordinary values are positive and the two denominators are positive, each normalized row is strictly increasing under proper inclusion. Their maximum is also strictly increasing: choose a maximizing row on the smaller set and observe its strict increase. Ordinary subset-genericity supplies the cutter's injectivity. The inventory contains nine goods, so all of the mixed theorem's hypotheses hold at the unchanged actual prices.

This use is exactly the first pooled cut in
[three-shared-two-protected.md](../../../analytical-continuation/three-shared-two-protected.md)
(original source blob c2b4a69bf50924b3986008a5525c825b15fc8594).
Only that file's initial pooled-cut construction is used. Its later private-favourite and three-plus-one arguments are not used.

## 3. Two-agent completion preserving both entering receipts

We use the positive-price two-agent completion lemma: an internally EFX physical partial allocation to two positive additive rows can be completed while weakly preserving each row's own receipt.

For completeness, its finite proof is as follows. Among partial EFX allocations retaining the two entering receipt floors choose one maximizing the sum of the two actual receipts. If both rows strictly envy the other's whole room, swapping the rooms improves both and gives envy-freeness, a contradiction. Suppose a good z is free.

For an old room X_i, an inclusion-minimal subset K of X_i+z that is strictly preferred to an old receipt by at least one row exists, since its old owner strictly prefers the entire X_i+z. Every proper subset of K is affordable to both rows from their old receipts. In particular all literal heads of K are affordable.

If row 1 envies X_2 whole, row 2 does not envy X_1 whole. Choose K inside X_1+z. If row 1 strictly prefers K, give it K and keep X_2. If it does not, row 2 strictly prefers K; give row 2 K and give row 1 X_2. The former allocation strictly improves one row, while the latter strictly improves both. The minimality of K pays its heads. In the latter allocation row 2 pays its former X_2 even whole from the strict improvement. Each allocation is physical and EFX, contradicting the maximum. The reversed envy case is identical.

If neither row envies the other's whole, choose such K_i inside X_i+z for each i. If its old owner strictly prefers K_i, the preceding one-owner improvement applies. Otherwise only the opposite row strictly prefers K_i. Nonenvy forces z to belong to each K_i. Put T_i=K_i-z and B_i=X_i-T_i. For i and its peer j,

\[
v_i(T_i+z)\le v_i(X_i)<v_i(T_j+z),
\quad
v_i(T_j+B_j)\le v_i(X_i)<v_i(T_j+z).
\]

Thus v_i(T_j)>v_i(T_i), v_i(B_i)\ge v_i(z)>v_i(B_j). Giving i the packet T_j+B_i for each i uses disjoint physical goods, strictly improves both rows, and is envy-free: each row prefers both the new top and the new bottom to those in its peer's new room. This contradicts maximality. No free good remains.

The source is
[common-favorite-top-three.md](../../../analytical-continuation/common-favorite-top-three.md),
original source blob aa10a66c0e01f6d1acf815e9b1ebfcdf273c6439.
The above proof uses positivity only to ensure an old owner strictly wants its old room plus an unassigned good. It does not assert preservation of room cardinalities.

## 4. Construct the first protected bank

Apply Section 2 on I. Denote the synthetic row's physical room by X and the actual A,B rooms by X_A,X_B.

If u(X)\le1, give X to an actual maximizing row, say C, and give bare h to D. At C, its own normalized receipt equals u(X), so the synthetic EFX comparisons imply all of C's actual rival-head comparisons. At D, every head of either actual A,B room has normalized D-value at most its u-value, hence at most u(X)\le1. Every head of X also has D-value at most v_D(X)\le f_D. A,B retain their rooms and see unchanged ordinary rooms and bare h. This is complete literal EFX, a contradiction.

Hence u(X)>1. Choose an inclusion-minimal F⊆X with u(F)>1. It strictly funds at least one of C,D, while every proper subset of F, and therefore every literal head, costs at most the marker in each protected row.

Because every ordinary pair is below each protected marker, |F|≥3. Each of A,B pays all literal heads of F from its old receipt: for any g∈F, the set F-g is contained in the actual deletion X-g from the old synthetic room.

Remove F and apply the two-agent lemma to A,B on I\F, retaining their original receipts X_A,X_B. Let their resulting complete internally EFX rooms be Y_A,Y_B. They still pay all heads of F.

Give F to a protected row it funds and give h bare to its peer. The only possible new EFX failure is a protected row's objection to a literal head of Y_A or Y_B. Without such a failure we would have complete EFX.

## 5. Construct the second bank and its complement

Choose an actual rejected head H of one of Y_A,Y_B. Some protected row prices it strictly above its marker: the bare protected row has exactly that marker, and the protected F-holder has an even larger funded receipt. Choose an inclusion-minimal J⊆H that strictly funds either protected row.

Then J is disjoint from F, has at least three goods, and every head of J is affordable from both protected marker floors. Put

\[
W=I\setminus(F\cup J).
\]

Since F and J each have at least three goods, |W|≤3. Thus both protected rows pay every W-head from their pair budgets.

Let A_0 be the actual outside row whose Y-room did not supply H, and let B_0 be the other outside row. The room W contains all of Y_{A_0}. From its old retained receipt, A_0 paid every F-head. It also paid H, and therefore J even whole, by the old two-agent EFX comparison. Its larger room W therefore pays every literal head of F and J.

Say a row *accepts* one room of the partition F,J,W when that room's whole value pays every literal head of the other two.

If B_0 cannot accept W, its favourite whole room of F,J,W must be a bank: the favourite whole room always pays every head of both other rooms. Give B_0 that bank, A_0 the room W, the other bank to a protected row it funds, and bare h to the remaining protected row. The two outside rows accept their rooms, while the protected rows pay all F,J,W heads from their marker floors. This is complete EFX.

Consequently both A and B accept W. If either could accept either bank, the same allocation with its peer on W would complete EFX. Thus neither outside row can accept either bank.

For i∈{A,B}, its more valuable bank has value max(v_i(F),v_i(J)), and pays all heads of both banks by nonnegativity. Since it is not acceptable, it must fail against an actual W-head. This proves

\[
H_i(W)>\max\{v_i(F),v_i(J)\}.
\]

The right side is positive, so W cannot be empty or a singleton. Therefore |W|≥2.

## 6. Why both banks have the same sole protected sponsor

Suppose F,J could be assigned to distinct protected sponsors, say C:F,D:J. Since both outside rows accept W, assigning W to either outside row yields an internally EFX ordinary triple.

If either outside row i funds W, these three actual ordinary owners are funded and internally EFX. They supply a forbidden four-funded partial by the guard exchange proved in Section 7 below.

Otherwise v_A(W)<f_A and v_B(W)<f_B. Give W to A, h bare to B, and the banks to their distinct protected sponsors. A accepts W. The bare B buys every head of each bank because it is smaller than W whole: indeed H_B(W)>max(v_B(F),v_B(J)), while v_B(W)<f_B. B also pays every W-head. The protected rows pay all other heads. This is complete EFX.

Thus no distinct protected sponsorship is possible. Both banks have a nonempty sponsor set within the two labels {C,D}. Failure of a matching of these two banks to distinct labels means both sponsor sets are the same singleton. Rename that actual sole sponsor C.

Finally |F|,|J|≥3, |W|≥2, and their sizes sum to nine. These constraints give precisely (3,3,3) and (3,4,2), up to exchanging the banks. This proves the source lemma.

## 7. Three actual funded ordinary rooms imply a forbidden four-funded partial

Suppose three distinct actual agents have disjoint ordinary rooms, mutually literal EFX and each worth at least their respective f_i. Provisionally assign bare h to the fourth row.

If that row buys every ordinary head, the allocation is already four-funded EFX. Otherwise give it a most valuable actual deletion head among the three ordinary rooms, and give bare h to the head's former owner. The entering ordinary owner strictly improves over its old f_i, hence is funded. At its own prices its selected head pays every surviving rival head by maximality. Each continuing ordinary owner already paid the selected head even whole by its former EFX comparison, so it pays all of the new room's heads. The displaced owner is funded at bare h.

Each such exchange releases one physical good and strictly reduces the number of assigned ordinary goods, while retaining three funded ordinary owners and their mutual literal EFX. There are finitely many ordinary goods, so the process terminates. At termination the bare holder pays all ordinary heads and the four actual recipients are funded at literal EFX. This contradicts the bad-profile inlet.

No conclusion about an arbitrary three-funded partial is inferred without these physical mutual-head comparisons.

## 8. Join to the disjoint-private proof and verification boundary

In the disjoint-private case, the exact actual pair sets are E_A={e}, E_B={f}, E_C=E_D=∅, with e∩f=∅. The two empty pair sets give exactly the protected-row hypothesis of Section 1. The standing positive generic bad-profile inlet supplies every other source hypothesis. Hence the source lemma applies to every such genuine input.

[DISJOINT_SINGLETON_PROOF_DRAFT.md](DISJOINT_SINGLETON_PROOF_DRAFT.md) excludes both resulting width patterns and every possible placement of the two native pairs. Its conditional bank entrance is discharged by this file. In particular a newly assigned active row need not be funded; its displayed head inequalities must still be checked.

Thus the **two-disjoint-edges, one distinct sole payer per edge** subcase of Worksheet 5 is closed by a written proof at the unchanged actual prices. This statement does not close the private adjacent-edge subcase.

The construction expands the actual-price source in
[common-two-protected-banks.md](../../../analytical-continuation/common-two-protected-banks.md),
original source blob a4a627bc043a88ffbbd9941c6e6a24a2060f8745.
The exact source checks were limited to the mixed existence endpoint and the two-agent hand lemma stated above. No numerical experiment or unverified certificate-template entrance is a dependency.
