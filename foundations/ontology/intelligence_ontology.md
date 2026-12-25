# Foundational Ontology of Intelligence (`HI-ONT-001`)

- **Provenance:** `ORIGINAL_DEFINITION`, `LITERATURE_SYNTHESIS`
- **Epistemic Tag:** `[FRAME]`
- **Date:** 2026-12-25
- **Contributors:** Tyler Roost (program concept & framing); AI assistant (structuring & synthesis)

## 1. Core Distinction: Capability vs. Reflective Organization

In AI discourse, *superintelligence* (`HI-DEF-002`) denotes comparative problem-solving capability relative to human baselines. *Hyperintelligence* (`HI-DEF-003`) is defined orthogonally as the **higher-order organization of intelligence** in which a system's governing structures—representation `R`, evaluative map `E_op`, optimization procedure `O`, inference procedure `I_op`, and transition dynamics `F`—can themselves be represented and operated upon by the system.

These two axes are **independent**:
- High capability, low reflective order: a specialized theorem prover or fixed-architecture game engine.
- Low capability, higher reflective order: a minimal toy system whose transition dynamics rewrite its own update rule under a verified invariant.

This separation is formalized and witnessed in `formal/lean/HyperintelligenceFoundations.lean` (`capability_not_order_monotone`).

## 2. Prior Uses of the Term "Hyperintelligence" `[OPEN]`

The term "hyperintelligence" has appeared in prior literature (e.g., distributed/collective intelligence discussions and speculative futurism). A systematic bibliographic audit of historical usages is tracked as `HI-OPEN-001` and has not yet been completed. Our definition is therefore explicitly **provisional**.

## 3. Program-Level Dependency Structure

```text
Hypermath (structures, invariants, ordinals)      ──┐
Hyperlogic (inference, reflection, limits)        ──┼── Hyperintelligence
Hyperphysics (physical realizability, bounds)     ──┤         │
Hyperethics (agency, patienthood, corrigibility)  ──┘         ▼
                                                        Intellidynamics
                                                              │
                                                              ▼
                                                  Advanced Intellidynamics
                                                              │
                                                              ▼
                                                Verifiable Intelligent Evolution
```

**Important boundary:** Linking to sibling repositories (`hypermath`, `hyperlogic`, `hyperphysics`, `hyperethics`, `ordinatics`, `verifier`) does not transfer their proofs or close their open obligations.
