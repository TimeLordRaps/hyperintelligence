# Hyperintelligence

**Foundational ontology, terminology, constraints, and cross-disciplinary architecture for the Hyperintelligence Research Program.**

> **Program triad:**
> - **[`hyperintelligence`](https://github.com/TimeLordRaps/hyperintelligence)** *(this repository)* — Grounding foundation: ontology, vocabulary, and mathematical/logical/physical/ethical constraints.
> - **[`intellidynamics`](https://github.com/TimeLordRaps/intellidynamics)** — Systematic synthesis of established and previously proposed scientific knowledge on intelligence dynamics.
> - **[`advanced-intellidynamics`](https://github.com/TimeLordRaps/advanced-intellidynamics)** — Original research frontier: endogenous valence, valence–will coupling, recursively valenced optimizers, and verifiable intelligent evolution.

## Scope & Dependency Topology

```text
Hypermath ────────┐
Hyperlogic ───────┤
Hyperphysics ────┼── Hyperintelligence
Hyperethics ─────┘          │
                            ▼
                     Intellidynamics
                            │
                            ▼
                 Advanced Intellidynamics
                            │
                            ▼
               Verifiable Intelligent Evolution
```

This diagram represents **conceptual dependencies**, not a strict hierarchy or a claim that every constituent discipline is novel. Each sibling foundation repository retains its own independent authority and definitions:

| Sibling Repository | Ground / Role | Integration Status |
|---|---|---|
| [`hypermath`](https://github.com/TimeLordRaps/hypermath) | `□`-based four-layer formal foundation (`L0_ground`–`L3_ordinatics`), Lean 4 translation, `FORM`/`FRAME`/`OPEN`/`HYPER` labels | Referenced; Lean 4 translation currently carries 0 admitted sorries (prior admissions withdrawn into machine-checked independence witnesses and inert `Claim` declarations; `source_adequacy`, `recursive_arithmetic_completeness`, and `self_derivation` remain open) |
| [`hyperlogic`](https://github.com/TimeLordRaps/hyperlogic) | `turn`-based L0 triangle (`shape → matter → reading → shape`), irreducible `closure`, `ax-triangle` | Referenced; not yet a full logic (no connectives/quantifiers/proof objects) |
| [`hyperphysics`](https://github.com/TimeLordRaps/hyperphysics) | Named physical-law citation & `Transport`/`Warrant` interface; units never transport | Referenced; static-law surface, no ground written |
| [`hyperethics`](https://github.com/TimeLordRaps/hyperethics) | `create` under immanence (`L0_creation`–`L4_consent`), `L2_governance`, `formation`, `compassion_geometry` | Referenced; normative independence preserved |
| [`ordinatics`](https://github.com/TimeLordRaps/ordinatics) | Exact ordinal arithmetic below `ω^ω`, bounded typed satisfaction | Referenced for ranking/ordinal-descent interfaces |
| [`verifier`](https://github.com/TimeLordRaps/verifier) | VSTD: portable, bounded, refutable evidence for computational claims and provenance graphs | Referenced for receipt & evidence boundaries |
| [`hyperdynamics`](https://github.com/TimeLordRaps/hyperdynamics) | Admissible transformations and path lifting between reality presentations without a global temporal axis | Referenced (public sibling repository) |
| [`grounded-hyperset-theory`](https://github.com/TimeLordRaps/grounded-hyperset-theory) | Accessible pointed graphs (APGs), Aczel AFA bisimulation, and cyclic self-reference | Referenced (public sibling repository) |
| [`metamathethicology`](https://github.com/TimeLordRaps/metamathethicology) | Combination-field analysis, including field-local P0 barrier synthesis | Referenced (public sibling repository) |

## Provisional Definition

**Hyperintelligence** is *not* simply defined as "intelligence exceeding superintelligence."

- **Superintelligence** generally concerns comparative intellectual *capability* (problem-solving breadth/performance relative to human baselines).
- **Hyperintelligence** investigates the *foundational and higher-order organization* of intelligence—including systems capable of operating upon their own governing structures (representation, evaluation, optimization, and inference procedures).

A system may exhibit higher-order reflective organization without possessing superhuman general intelligence. This is formally witnessed in [`formal/lean/HyperintelligenceFoundations.lean`](formal/lean/HyperintelligenceFoundations.lean) and modeled in [`reference-models/foundation_model.py`](reference-models/foundation_model.py).

## Repository Structure

```text
hyperintelligence/
  README.md
  RESEARCH_CHARTER.md
  EPISTEMIC_POLICY.md
  TERMINOLOGY.md
  ROADMAP.md
  CITATION.cff
  LICENSE_STATUS.md
  CONTRIBUTING.md
  foundations/
    ontology/intelligence_ontology.md
    hypermath/primitives.md
    hyperlogic/
      primitives.md
      paradox_foundations.md
    hyperphysics/constraints.md
    hyperethics/constraints.md
  correspondence/cross_domain_map.md
  schemas/provenance_record.schema.json
  knowledge-graph/graph.json
  formal/lean/
    HyperintelligenceFoundations.lean
    ParadoxFoundations.lean
  reference-models/foundation_model.py
  tests/test_foundations.py
```

## Quickstart & Verification

```bash
python -m pip install pytest jsonschema
pytest -v
python reference-models/foundation_model.py
```

Lean 4 formalization check (standalone, no Mathlib required; tested on Lean 4.36.0):

```bash
lean formal/lean/HyperintelligenceFoundations.lean
lean formal/lean/ParadoxFoundations.lean
```

## Epistemic & Licensing Notice

Every substantive claim carries both a provenance class (e.g., `ORIGINAL_DEFINITION`, `EXTERNAL_RESULT`, `FORMALLY_VERIFIED_RESULT`) and an epistemic tag (`[FORM]`, `[FRAME]`, `[OPEN]`, `[HYPER]`). See [`EPISTEMIC_POLICY.md`](EPISTEMIC_POLICY.md) and [`LICENSE_STATUS.md`](LICENSE_STATUS.md). No private repositories, private datasets, local filesystem paths, credentials, or private transcript material is included.
