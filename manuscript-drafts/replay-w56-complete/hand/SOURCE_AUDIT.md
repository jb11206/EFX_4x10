# Pro prompt 56 — actual source, price and terminal audit

This is the source interface used in [PROOF.md](PROOF.md). It records where the older proofs use their price and source data, proves the elementary licences needed for those uses, and identifies the exact limits of the reuse. All historical references below are pinned to **4338dc5e56544ada3b3bd8ded03838e0b2d7b6aa**.

## 1. The actual source being used

Fix the current actual marked profile \(f\). For an appointed agent \(W\), write
\[
M_W=\max_{g\in I}v_W(g).
\]
The task's attained-source inlet supplies a number \(\eta_W\) with
\[
M_W<\eta_W<f_W
\tag{A1}
\]
and an actual one-free literal EFX partial with:

- bare \(h\) at an actual agent \(B\ne W\);
- an ordinary receipt \(R\) at \(W\), of value \(\eta_W\);
- ordinary receipts at the other two actual rows, each funded at its own current marker;
- one actual ordinary spare;
- every literal deletion comparison at the actual prices.

The crucial maximality is over the eligible partial-allocation family, not merely a numerical maximum over the displayed one-free source charts. In particular, any literal EFX partial with bare \(h\) away from \(W\), the other two ordinary owners funded, and an ordinary \(W\)-receipt of value strictly between \(M_W\) and \(f_W\), has \(W\)-value at most \(\eta_W\). The supplied one-free representative attains that maximum.

These are the genuine source data stated in [actual attained eta](foundation-designated-eta-complete.md). The source theorem is quantified over an actual positive subset-generic strict common-favourite bad profile. It is not restricted to a market before the programme's normalization and does not require a K4 or pair-cap premise. The task supplies this source at the selected actual marker.

The original-price graph theorems may appoint different rows in different branches. For each branch we instantiate the source at its own actual appointed row. A finite secondary maximization, when used by a cited proof, is within that proof's finite nonempty admissible family of primary attaining maps. It retains the physical owners and rooms of the selected map. It neither identifies independently selected witnesses nor asserts that every primary maximizer has a particular width.

## 2. Literal bare-favourite repair

### Lemma A — repair of an internally EFX ordinary stock

Suppose \(h\) is bare at one agent and the other three ordinary owners satisfy all their literal comparisons with each other. Their comparisons to bare \(h\) are automatic. Suppose all three ordinary owners are funded.

Then there exists a true four-funded literal EFX partial on the same goods.

**Proof.** Only the bare holder's outgoing comparisons may fail. If it rejects any rival head, select a head \(H\) of maximum value to that holder among all actual one-good-deletion heads of its ordinary rivals. Give \(H\) to that holder and give bare \(h\) to the former owner of the room containing \(H\).

The entering ordinary owner values \(H\) strictly above its previous marker receipt, so it is funded. By the maximal-head choice it buys every head of every other ordinary room still present. Its comparison with bare \(h\) is trivial.

For any continuing ordinary observer, the new ordinary room is a subset of a previously observed room. Each of its actual heads is a subset of an actual head of that old room: for a deleted good \(g\in H\), use the old room's deletion of that same \(g\). Nonnegative additivity therefore preserves the comparison. Other rivals are unchanged or replaced by bare \(h\).

Thus only the newly bare holder can fail. Exactly one ordinary good from the displaced room becomes unassigned, while \(h\) remains assigned and bare. The assigned ordinary cardinality strictly decreases at each repair. Every own receipt remains funded. After finitely many repairs all literal comparisons hold, giving the claimed genuine partial. \(\square\)

The proof uses actual deletion, so it also handles a zero-valued deleted good if such a price is present in a subsidiary weak-price argument. Strict decrease is in physical cardinality.

### Lemma B — repair of an improved designated stock

Suppose instead that two ordinary owners are funded and the third is the designated row \(W\), with an ordinary receipt \(U\) satisfying
\[
v_W(U)>\eta_W.
\]
Suppose the three ordinary owners are internally literal EFX, and \(h\) is bare at the fourth row. Then the actual bad profile is contradicted.

**Proof.** If \(v_W(U)\ge f_W\), Lemma A gives a forbidden four-funded partial immediately.

Otherwise run the same repair. If \(W\) is displaced, it receives bare \(h\), the entering owner receives a genuinely funded head, and the other ordinary owners were funded. Lemma A then gives a forbidden four-funded partial.

If \(W\) is never displaced, the process terminates with its original \(U\), the other ordinary rows funded, bare \(h\) elsewhere, and all literal EFX comparisons. Its value is between \(M_W\) and \(f_W\), and exceeds \(\eta_W\); this contradicts the genuine eligible maximum. \(\square\)

These lemmas are the exact source-to-terminal implication when an encoded “stock” word checks the ordinary owners but leaves the bare holder's outgoing comparisons to repair. One must not describe every such raw word as already EFX at all four rows.

The same repair is written in [the actual relowering source](foundation-eta-relowering-physical-pair-stability.md). It does not require a stock of two disjoint pairs with distinct sponsors.

## 3. Legal movement of one actual marker

### Lemma C — one-coordinate lowering above the attained maximum preserves badness

Change only the nominated row \(W\)'s valuation of the physical good \(h\), choosing
\[
\eta_W(f)<f'_W\le f_W.
\tag{A2}
\]
Keep every ordinary value and every other row's marker fixed. Then no complete literal EFX allocation and no true four-funded literal partial exist at the new profile.

**Proof.** Suppose either type of exit exists at the new profile. Distinguish the actual location of \(h\).

**\(W\) owns \(h\).** Restore the original \(f_W\). The only row whose valuations change is \(W\); its own value increases and its rival rooms contain no \(h\), so its outgoing comparisons improve. Other observers are unchanged. A complete allocation remains complete EFX. In the partial case \(W\)'s receipt remains at least its restored marker because the other goods have nonnegative value; all other funding inequalities are unchanged. Either exit contradicts original badness.

**Another row owns bare \(h\).** For a complete allocation, restoration changes no nonempty rival head observed by \(W\), so complete EFX persists. For a funded partial, \(W\) retains an ordinary receipt worth at least \(f'_W>\eta_W(f)\); the other two ordinary owners remain funded at their original markers and all head comparisons are unchanged. If \(W\)'s receipt also reaches \(f_W\), this is an original four-funded partial. Otherwise it is an original eligible partial above \(\eta_W(f)\). Both are impossible.

**Another row owns a room containing \(h\) and an actual companion.** Delete that companion in the EFX test of each other row. Every such outside row must afford the exposed \(h\), and therefore reaches its marker at the changed profile. In particular the two non-\(W\) outside rows are genuinely funded at their original markers and \(W\)'s ordinary receipt is at least \(f'_W>\eta_W(f)\).

Replace the mounted \(h\)-room by bare \(h\), leaving its ordinary companions unallocated, and restore \(f_W\). The three ordinary owners still satisfy their mutual EFX comparisons; their comparison to the bare room is trivial. Apply Lemma B. It yields an original four-funded exit or an eligible improvement, both impossible.

**\(h\) is unallocated.** This can occur only in the partial case. Vacate any one non-\(W\) ordinary room and give its holder bare \(h\), restore \(f_W\), and leave the other three ordinary rooms fixed. Two are funded at original markers and \(W\)'s receipt is above \(\eta_W(f)\). Their mutual EFX comparisons persist. Lemma B again contradicts badness.

These cases exhaust the actual physical positions of \(h\). \(\square\)

This proves the legality needed by the internal one-row apertures independently of any exact-seven or exact-eight theorem. It is not an argument that an arbitrary change of marker preserves the paid graph.

## 4. Preserving the actual row–pair labels and source family

Let \(\mathcal C_W\) be the pairs personally cold at \(W\) at the current input, and define
\[
c_W=\max\bigl(\{0\}\cup\{v_W(p):p\in\mathcal C_W\}\bigr),
\qquad
L_W=\max\{\eta_W(f),c_W\}.
\tag{A3}
\]
Then \(L_W<f_W\). Choose \(f'_W\) with
\[
L_W<f'_W<f_W
\]
and below every ordinary subset value strictly greater than \(L_W\). There is a nonempty such interval because there are finitely many subset values. Choose it outside the finite set of marker genericity boundaries as well.

Lemma C preserves badness. Since \(\eta_W(f)>M_W\), the favourite is still strict. Every old paid pair remains paid because its price is at least \(f_W>f'_W\); every personally cold pair remains cold because its price is at most \(c_W<f'_W\). Other rows have not changed. Consequently **every individual payer flag**, not just the aggregate graph or its edge count, stays fixed.

The designated eligible family for \(W\) also stays fixed. In each such map \(W\) is ordinary and \(h\) is bare at another row. Thus the changed marker occurs in no nonempty literal head in \(W\)'s outgoing comparisons. All other rows' values and funding requirements are unchanged.

Every previously eligible \(W\)-receipt has value at most \(\eta_W(f)<f'_W\), so it remains deficient at the lower marker and is still eligible. Conversely, a map eligible at \(f'_W\) is also eligible at the larger original \(f_W\). Thus the two eligible families coincide and their primary maxima coincide. A specified secondary rule on the same admissible source family is preserved when its comparisons depend only on unchanged ordinary prices, unchanged own-receipt values, and fixed physical label order. Any other secondary objective requires its own invariance proof; no arbitrary marker-dependent objective is covered by this assertion. In particular, a one-free physical witness selected by such a rule, with its named owners and spare, may be retained in this one-row move.

For every ordinary packet \(Z\), the only general packet conclusion is
\[
v_W(Z)\ge f'_W
\quad\text{or}\quad
v_W(Z)\le\eta_W(f)
\quad\text{or}\quad
v_W(Z)\le c_W.
\tag{A4}
\]
Indeed a value below \(f'_W\) cannot lie strictly above \(L_W\). If the third alternative is needed with \(c_W>0\), an actual personally cold pair attains \(c_W\). If \(c_W=0\), that alternative is already contained in the eta alternative by (A1).

Equation (A4) does **not** imply either of the stronger statements
\[
v_W(Z)\ge f'_W\ \text{or}\ v_W(Z)\le\eta_W,
\qquad
v_W(R\cup\{g_{\rm spare}\})\ge f_W.
\]
The cold-pair alternative cannot be discarded without a further local argument.

The [fixed cold-pair floor](foundation-eta-relowering-with-fixed-cold-pair-floor.md) and the [adjacent-two-common whole-graph source](upstream-5d7c95982150389b2b52ebfa77263a10ed9c9e03.md) explicitly state this safe source interface. The historical graph theorems absorb their own further causal height or role alternatives; our citation join does not require selecting several rows' sources simultaneously or asserting a stronger two-way guard at the current marker.

## 5. What was checked in the reused graph statements

[SOURCES.md](SOURCES.md) gives the thirty exact citations. Their common theorem-level inlet matches PROOF.md Section 1. The final statements explicitly use original prices, actual payers, and actual attained sources where required.

Particular joins checked in this audit are:

| Graph references | Source check |
|---|---|
| G01 | Invoke the final all-height star–triangle join, including the H2/H3 correction overlays. The initial H7 theorem alone is narrower. The final source map orders dependencies causally. |
| G02 | All original-height and actual-source roles are joined. The source distinguishes actual attainment from its internally licensed same-graph aperture. |
| G06 | Both direct original-price limbs and attained-source limbs are included. Its SOURCE-BOUNDARY.md is the source map; no original paid-padding condition is assumed. |
| G07 | The interval is above actual eta and every personally cold pair; it preserves the eligible family and fixed source choice. |
| G08 | The whole square-core join expressly needs neither a count-eight transfer nor an upper-Gamma premise. It cites the actual source and capped-receipt completion as separate established inputs. |
| G09 | The unique-three-matching filter follows from the actual distinct-payer stock exit in PROOF.md Lemma 2.1. The roles W126, W110 and W78 have a documented causal order. |
| G12 | The complete H5, H4 and H3 join is stated at original prices, without the generic intermediate gap or Gamma-minus. |
| G15 and G17 | Their separate original H4/H5 source groups exhaust each physical graph; the two graphs are not merged. |
| G23 | The two residual groups and structural hand cases are exhaustive at original prices; no changed-support or higher-role premise is needed. |
| G14, G24 and G27 | Recovered source errata explicitly identify the correct physical graph and signed source. G27 uses SHARED-EDGE-PENDANT-FAMILY.md and its actual designated mask 92. |

The remaining references are the explicitly complete original-price entries in the main ledger or recovered packages. None is being promoted from a pure-star height result or the unrelated two-active exception slice.

The stand-alone hand correction [old short with an actual private refund](foundation-old-short-actual-private-refund.md) was also checked directly. Its new funded pair rooms expose only ordinary atoms, and its continuing trio has all actual pair heads globally cold; this supplies the claimed literal four-funded exit without a hypothetical append comparison. The correction states its extra coldness or earlier-role condition where higher-height applications need one.

The [source-premise audit](foundation-SOURCE-PREMISE-AUDIT.md) was read. Its warnings about padded payment, bare-holder whole-room swaps, and equality of the two normalizations have not been used as assumptions here. The final original-price endpoints cited above, including their corrections, are the dependencies.

The optional seven-to-eight successor argument in eta-relowering-live-seven-graphs.md is not a dependency. Neither a general no-three-cover theorem nor the disputed source guard in unrelated exact-five or higher-count tapes is imported.

## 6. Exact arithmetic and Boolean soundness

The thirty graph theorems have their published hand source maps and exact replays. They are imported at theorem level; this task did not newly replay every historical archive.

As a source-code spot check of the interface, the small star–triangle H7 gzip archive (historical spot-check object, not supplied here as the original gzip) was previously read, decoded, CRC32/uncompressed-length-checked and inspected in JavaScript. Its Git blob is `95451a3699c18cfb10efac9bd10c58da1b3fc571`; the source publishes archive SHA-256 `1cf97fbfd23977500cc9d6f413ea3d599d706de55b6b2b4fd16965bb81344fde`. The latter SHA-256 was not independently recomputed here. No Lean or archived terminal program was run. The inspected internal paths are under `star-triangle-h7/`, including the two signed-source hand notes, `replay_h7.py`, `capsules.json`, and the modules below. Its actual modules support the following distinctions:

- `lib/seven_actual.py` inserts the packet clause with all personally cold-pair alternatives, as in (A4).
- `lib/boards.py` contains the real old-source EFX inequalities, funded continuing receipts, the designated deficit, and the singleton floor. It does not add a blanket original payment for the old room plus spare.
- `lib/eta_discounted_stock_base.py` keeps non-atomic head comparisons rather than pruning them by an unsupported marker-payment assumption.
- `Forms.ge(i,A,B)` represents the exact forty-coordinate linear form \(v_i(A)-v_i(B)\ge0\); a negated literal means its strict negation.
- The integer checker verifies strictly positive integer coefficients, exact cancellation in every coordinate, and at least one strict term in a contradiction. Such a positive sum would give \(0>0\), so the corresponding clause is valid over arbitrary real valuations.
- The RUP checker verifies each subsequent clause by unit propagation under its negation from the already validated clauses, and requires a final empty clause.
- Ownership words use disjoint physical good sets. Complete words cover all ten goods. Heads are generated by deleting every actual good.

The overall source-to-terminal implication is therefore as follows. A genuine bad source in one of a historical proof's exhaustive source branches realizes its actual linear source conditions. Absence of complete EFX validates the complete-word denials. Absence of four-funded EFX validates the funded-stock denials by Lemma A. Attained maximality validates the improved-source denials by Lemma B. The exact real-linear implications and Boolean certificate then contradict that source branch. The source/geometry census and the hand argument establishing the branch are separate indispensable parts of each cited whole-graph theorem; a numerical tape alone is not being used as that census.

The same logical distinction applies to our new finite graph check. Its output proves a graph partition only. The hand exclusions and thirty theorem applications give the mathematical contradiction for the associated actual prices.

## 7. Audit conclusion

The hypotheses of every cited whole-graph theorem are accounted for by the task's actual inlet, the elementary no-rainbow and no-K4 arguments in PROOF.md, and the source interfaces above. No extra price witness, physical continuing owner common to different sources, simultaneous padded budget, or intermediate-price gap has been assumed.

This closes the source-price join for Pro prompt 56. The independently checked new census and hand arguments, together with exact citation of the published whole-graph results, prove the assigned leaf. The historical archive replays remain historical evidence; their results are not represented as newly executed in this session.
