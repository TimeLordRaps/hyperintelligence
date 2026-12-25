# Hyperlogic Primitives (`HI-LOG-001`)

- **Provenance:** `LITERATURE_SYNTHESIS`, `EXTERNAL_DEFINITION`
- **Epistemic Tag:** `[FRAME]`
- **Sibling Reference:** [`TimeLordRaps/hyperlogic`](https://github.com/TimeLordRaps/hyperlogic) (`turn`-based L0 triangle; explicitly notes it is not yet a full logic).

## Distinction of Modification Levels

When a system modifies its own reasoning, keep these targets strictly separate:

1. **Reasoning strategy** (search heuristic / tactic ordering within fixed rules).
2. **Inference rules** (soundness must be re-established).
3. **Axioms** (consistency and model class may change).
4. **Proof system** (expressive power and proof complexity may change).
5. **Representations / syntax** (encoding fidelity and decoding soundness).
6. **Semantics** (model-theoretic interpretation).

## Fundamental Limits

Any reflective reasoning architecture must respect:
- Gödel's incompleteness theorems (for sufficiently expressive consistent formal systems).
- Tarski's undefinability of truth.
- Löb's theorem and reflective stability obstacles (self-trust traps).
- Rice's theorem and undecidability of nontrivial semantic properties.
- Computational complexity bounds on proof search and verification.

## Candidate Invariants Under Reflective Modification

- Preservation of soundness with respect to a declared base checker (proof-carrying computation).
- Preservation of type safety / schema validity.
- Preservation of explicit safety predicates (`Corrigible`, bounded resource budget).
