# Actual attained eta, including the literal weak native-tie exit

The independently rebuilt [source archive](native-tie-unconditional-source.tar.xz) has SHA-256 `b0e282a45f3fb11132a44a041355cad76ae649793020ab0e12079458d4921324`. All 46 project units rebuilt in a fresh output directory; Lean reports only `propext`, `Classical.choice`, and `Quot.sound` for the endpoint. No GitHub Actions or nonstandard axioms are needed.

This source-only archive contains the complete project import closure for
a checked intermediate 4-by-10 EFX result. No proof-specific source or
compiled objects beyond this archive are required. Mathematical model:
finite physical labelled goods, additive prices, every literal deletion
including zero-valued goods. The strict complete-or-four-funded theorem
uses three shared favourites and one distinct favourite; actual native
tie exit preserves the original tied prices and physical owner maps.

Lean 4.36.0 (611c117) and Mathlib
fc4f59e577feb1a4956671bc04ac18aaaf8cd842.
With the matching compiled Mathlib import directories on LEAN_PATH and
the matching lean executable on PATH:

    bash replay.sh <fresh-output>

The replay verifies each source hash then compiles the import DAG in
ordinary Lean with -j1 --trust=0. The final declarations and their
standard axiom set are printed by the kernel.

## Endpoints

- FourTenFrontier.NativeTieMixedInlet.actual_eta_chain
- FourTenFrontier.NativeTieMixedInlet.weak_native_tie_exit
- FourTenFrontier.NativeTieMixedInlet.strict_complete_or_funded
- FourTenFrontier.NativeTieMixedInlet.protected_input
- FourTenFrontier.NativeTieMixedInlet.residual_input
- FourTenFrontier.NativeTieMixedInlet.exists_mixed
- FourTenFrontier.NativeTieMixedProtected.protected_solution

The eta theorem assumes nine ordinary goods, the original strictly
common marker above all ordinary singleton prices, positive
subset-generic ordinary data and the genuine absence of complete EFX
and funded stock at that original marker. It returns simultaneously
the exact attained designated threshold at every row, physical
one-free stock with h bare, and the exact adopted downward price
characterisation. No native-tie, complete 4-agent, or 3-agent existence
callback is assumed. No unconditional 4-by-10 EFX existence is claimed.

The mixed-three potential argument follows Akrami, Alon, Chaudhury,
Garg, Mehlhorn and Mehta, “EFX Allocations: Simplifications and
Improvements”, arXiv:2205.07638, §4, specialised to an additive
cutter, a strictly monotone middle price, and an additive chooser.
The protected theorem initialises the potential from a given
literal two-room floor. The proof uses additivity at the chooser
and does not assume it of the synthetic maximum.

## Optional same-marker normalisation bridge

[NativeTieNormalizedEta.lean](NativeTieNormalizedEta.lean) composes the simultaneous actual last-gap normalisation with the attained η theorem at the **same actual marker vector**. It uses the original positive/generic, common-favourite, no-complete and no-four-funded conditions, does not infer no-K4 or a pair cap, and is not part of any relowered chart. First run the source archive replay above. Add its output directory to `LEAN_PATH` and check this source with `lean -j1 --trust=0 NativeTieNormalizedEta.lean` from the repository workspace. An independent build against the fresh archive replay passed; the endpoint has only the three standard axioms.
