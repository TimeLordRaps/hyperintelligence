/-
  HyperintelligenceFoundations.lean
  Standalone Lean 4 formalization (no Mathlib dependency).
  Tested on Lean 4.36.0.

  Establishes three modest, exact, zero-sorry structural results:
  1. Capability rank and reflective order are independent axes:
     there exist finite systems where a strictly higher-order system
     has strictly lower capability rank (`capability_not_order_monotone`).
  2. Composition of invariant-preserving operator modifications
     preserves the invariant (`compose_preserves_invariant`).
  3. By induction, any finite sequence of admissible modifications
     starting from an invariant-satisfying system stays invariant-safe
     (`iter_preserves_invariant`).
-/

namespace Hyperintelligence

/-- Minimal profile separating comparative capability from reflective order. -/
structure IntelligenceProfile where
  capabilityRank  : Nat
  reflectiveOrder : Nat
  deriving Repr, DecidableEq

/-- A system with an explicit state, governing operator index, and profile. -/
structure GoverningSystem (State : Type) where
  state   : State
  opIndex : Nat
  profile : IntelligenceProfile

/-- Concrete witness: high-capability fixed-policy system vs. low-capability reflective system. -/
def fixedEngine : IntelligenceProfile :=
  { capabilityRank := 100, reflectiveOrder := 0 }

def reflectiveToy : IntelligenceProfile :=
  { capabilityRank := 2, reflectiveOrder := 2 }

/--
  Theorem 1: Higher reflective order does NOT imply higher capability rank.
  Witnesses the foundational distinction between hyperintelligence
  (higher-order organization) and superintelligence (capability magnitude).
-/
theorem capability_not_order_monotone :
    ∃ a b : IntelligenceProfile,
      a.reflectiveOrder < b.reflectiveOrder ∧
      b.capabilityRank < a.capabilityRank := by
  exact ⟨fixedEngine, reflectiveToy, by decide, by decide⟩

/-- An operator modification on a system state type. -/
abbrev Modification (State : Type) := GoverningSystem State → GoverningSystem State

/-- Predicate stating that a modification preserves a structural invariant `Inv`. -/
def Preserves {State : Type} (Inv : GoverningSystem State → Prop) (m : Modification State) : Prop :=
  ∀ s : GoverningSystem State, Inv s → Inv (m s)

/--
  Theorem 2: Sequential composition of invariant-preserving modifications
  preserves the invariant.
-/
theorem compose_preserves_invariant
    {State : Type}
    {Inv : GoverningSystem State → Prop}
    {m₁ m₂ : Modification State}
    (h₁ : Preserves Inv m₁)
    (h₂ : Preserves Inv m₂) :
    Preserves Inv (fun s => m₂ (m₁ s)) := by
  intro s hs
  exact h₂ (m₁ s) (h₁ s hs)

/-- Identity modification always preserves every invariant. -/
theorem id_preserves_invariant {State : Type} (Inv : GoverningSystem State → Prop) :
    Preserves Inv (fun s => s) := by
  intro s hs
  exact hs

/-- Apply a list of modifications in order from left to right. -/
def applyChain {State : Type} : List (Modification State) → GoverningSystem State → GoverningSystem State
  | [], s => s
  | m :: ms, s => applyChain ms (m s)

/--
  Theorem 3: Applying any finite chain of invariant-preserving modifications
  to an invariant-satisfying system yields an invariant-satisfying system.
-/
theorem chain_preserves_invariant
    {State : Type}
    {Inv : GoverningSystem State → Prop}
    (ms : List (Modification State))
    (h : ∀ m ∈ ms, Preserves Inv m) :
    Preserves Inv (applyChain ms) := by
  induction ms with
  | nil =>
      intro s hs
      exact hs
  | cons m rest ih =>
      intro s hs
      have hm : Preserves Inv m := h m (List.mem_cons_self ..)
      have hrest : ∀ m' ∈ rest, Preserves Inv m' :=
        fun m' hm' => h m' (List.mem_cons_of_mem m hm')
      exact ih hrest (m s) (hm s hs)

end Hyperintelligence

#print axioms Hyperintelligence.capability_not_order_monotone
#print axioms Hyperintelligence.compose_preserves_invariant
#print axioms Hyperintelligence.chain_preserves_invariant
