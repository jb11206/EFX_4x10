import FourTen.FrontierEta.NativeTieMixedInlet

namespace FourTenFrontier.NativeTieNormalizedEta
open Finset FourTen.HeadDeletion FourTenFrontier.UpperGap
set_option linter.unusedSectionVars false

variable {G : Type} [Fintype G] [DecidableEq G]

/-- Exact simultaneous last-gap normalization and attained designated eta
on the SAME physical profile and marker vector. No upstream existence or
tie callback occurs. No K4 or cap conclusion is asserted. -/
theorem normalize_then_attain (v : Fin 4→G→ℝ) {I : Finset G} {h : G}
    (nine : I.card=9) (off : h∉I) (nn : ∀i g,0≤v i g)
    (positive : ∀i g,g∈I → 0<v i g) (generic : SubsetGeneric v I)
    (fav : Valid v I (fun i=>v i h)) (noComplete : ¬Complete v (insert h I))
    (noFunded : ¬AllFunded v (insert h I) h) :
    ∃ γ f η : Fin 4→ℝ,
      Thresholds v I γ ∧ Valid v I f ∧ BadAt v I h f ∧
      LastGap v I γ f ∧ SubsetGeneric (Mark v h f) (insert h I) ∧
      ¬Stock v I γ ∧ (∀ i S,S⊆I → (f i≤cash (v i) S ↔ γ i≤cash (v i) S)) ∧
      ∀ a,0<η a ∧ η a<f a ∧ (∀g∈I,v a g<η a) ∧
      FourTenFrontier.EtaLowering.UpperDesignated v I h f a (η a) ∧
      (∃ (X : Fin 4→Finset G) (r : Fin 4) (z : G),
        FourTenFrontier.EtaMaximum.Eligible v I h f a X ∧
        r≠a ∧ X r={h} ∧ cash (v a) (X a)=η a ∧
        FourTenFrontier.DistinctPads.freeGoods (insert h I) X={z}) ∧
      ∀ lo : Fin 4→ℝ, (∀i,0≤lo i) → (∀i,lo i≤f i) → (∀i,i≠a → lo i=f i) →
        (Complete (Mark v h lo) (insert h I) ↔ lo a≤η a) := by
  obtain ⟨γ,f,t,vf,bad,lg,gen,nostock,same⟩ :=
    FourTenFrontier.Normalized.actual_normalized_frontier v nine off nn positive generic fav noComplete noFunded
  obtain ⟨η,attained⟩ :=
    FourTenFrontier.NativeTieMixedInlet.actual_eta_chain v nine off nn positive vf generic bad
  exact ⟨γ,f,η,t,vf,bad,lg,gen,nostock,same,attained⟩

#print axioms normalize_then_attain
end FourTenFrontier.NativeTieNormalizedEta
