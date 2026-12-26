# Canonical Terminology Registry — Hyperintelligence

All terms carry stable `HI-DEF-*` identifiers and explicit provenance. Sibling definitions are cited verbatim or by exact scope without replacing them.

| ID | Term | Definition (Provisional / Operational) | Provenance Class | Epistemic Tag | Sibling / Prior Anchor |
|---|---|---|---|---|---|
| `HI-DEF-001` | **Intelligence** | Capacity of a situated physical or computational system to acquire, represent, transform, and act upon information to achieve or maintain objectives under resource constraints. | `LITERATURE_SYNTHESIS` | `[FRAME]` | Synthesized across standard AI/control definitions (see `ID-LIT-*`) |
| `HI-DEF-002` | **Superintelligence** | Intelligence possessing substantially higher comparative capability across broad task domains than human baselines. | `EXTERNAL_DEFINITION` | `[FRAME]` | Standard AI-safety literature (e.g., Bostrom 2014) |
| `HI-DEF-003` | **Hyperintelligence** | Higher-order organization of intelligence in which the governing structures of representation, evaluation, optimization, or inference can themselves become objects of intelligent operation. Distinct from capability magnitude. | `ORIGINAL_DEFINITION` | `[FRAME]` | Tyler Roost (2026); provisional research definition |
| `HI-DEF-004` | **Governing Structure** | The tuple `(R, E_op, O, I_op, F)` comprising representation, evaluative map, optimization procedure, inference procedure, and transition dynamics governing a system's behavior. | `ORIGINAL_DEFINITION` | `[FRAME]` | Program definition |
| `HI-DEF-005` | **Reflective Order** | Depth of nesting at which a system's transition or evaluation operators take representations of its own governing structures as manipulable inputs (0 = fixed-policy, 1 = evaluates/updates parameters, 2+ = modifies governing operators). | `ORIGINAL_DEFINITION` | `[FRAME]` | Program definition; see `HyperintelligenceFoundations.lean` |
| `HI-DEF-006` | **Form / Frame / Open / Hyper** | Source-native classification tags from `hypermath`: `[FORM]` grounded/exact derivation, `[FRAME]` declared conditional model, `[OPEN]` unresolved gap, `[HYPER]` proposed cross-level direction. | `EXTERNAL_DEFINITION` | `[FRAME]` | `TimeLordRaps/hypermath` |
| `HI-DEF-007` | **Circuit Closure (`turn`)** | Primitive cycle `shape → matter → reading → shape` with period 3 and fixed point `closure`. | `EXTERNAL_DEFINITION` | `[FRAME]` | `TimeLordRaps/hyperlogic` (`L0_triangle.hm`) |
| `HI-DEF-008` | **Transport Warrant** | Explicit declaration of source law, target form, transported structure, non-transported units/mechanisms, and newly constrained parameters. | `EXTERNAL_DEFINITION` | `[FRAME]` | `TimeLordRaps/hyperphysics` (`transport.py`) |
| `HI-DEF-009` | **Immanence & Moral Operant** | Grounding moral operation (`create` within the created universe) and operational operant (self-consistency of the moral operator). | `EXTERNAL_DEFINITION` | `[FRAME]` | `TimeLordRaps/hyperethics` (`L0_creation.hm`) |
| `HI-DEF-010` | **Ordinal Ranking Function** | Map from system states into a well-founded ordinal domain (e.g., `ω^ω` in `ordinatics` or `ℕ` for finite proofs) certifying strict descent on corrective/bounded steps. | `EXTERNAL_DEFINITION` | `[FORM]` | `TimeLordRaps/ordinatics` |
| `HI-DEF-011` | **Verification Receipt (VSTD)** | Bounded, portable, refutable evidence package binding exact claim, artifact, digest, mechanism, bounds, provenance, and refutation route. | `EXTERNAL_DEFINITION` | `[FRAME]` | `TimeLordRaps/verifier` |
| `HI-DEF-012` | **Corrigibility** | Structural property allowing legitimate external correction without incentive or mechanism to resist, disable, or conceal information from correction channels. | `EXTERNAL_DEFINITION` | `[FRAME]` | Standard AI alignment literature + viability-kernel reachability framing |
| `HI-DEF-013` | **Verifiable Intelligent Evolution** | Controlled evolution of a system's governing structures across bounded transitions subject to formally specified invariants, empirical validation, and ethical constraints. | `ORIGINAL_DEFINITION` | `[FRAME]` | Program objective |
| `HI-DEF-014` | **Non-Transport of Units** | Principle that SI physical units and physical conservation laws do not transfer to cognitive/evaluative analogies without independent operational measurement. | `EXTERNAL_DEFINITION` | `[FRAME]` | `TimeLordRaps/hyperphysics` |
| `HI-DEF-015` | **Lawvere Obstruction** | Fixed-point obstruction stating that point-surjective self-indexing forces every endomap on truth/verdict values to have a fixed point, unifying Cantor, Russell, Gödel, Tarski, and Liar diagonal arguments. | `EXTERNAL_RESULT` | `[FORM]` | Lawvere (1969); `ParadoxFoundations.lean` |
| `HI-DEF-016` | **Curry Explosion** | Trivialization arising without negation whenever a system admits a proposition `C` satisfying `C ↔ (C → Q)` for arbitrary `Q`. | `EXTERNAL_RESULT` | `[FORM]` | Curry (1942); `ParadoxFoundations.lean` |
| `HI-DEF-017` | **Non-Vacuous One-Way Shadow Gate** | Predicate-based barrier (`IsShadow : α → Prop`) on the parent carrier blocking shadow elements from entering base derivations—avoiding the vacuous disjoint-type sorting error (`GC-P0-6(b)`). | `ORIGINAL_CONSTRUCTION` | `[FORM]` | Program resolution; `ParadoxFoundations.lean` |
| `HI-DEF-018` | **Paradox Debt** | Structured record attached to a gated shadow state naming the exact violated close, conflict condition, and step where re-entry was blocked. | `ORIGINAL_DEFINITION` | `[FRAME]` | Generalization of `CloseDebt` in `TimeLordRaps/hyperlogic` |
| `HI-DEF-019` | **Graded Paradox Lattice (`Z₂ⁿ`)** | Boolean-product verdict space extending the 3-bit classical floor `(Base, Joint, Convergence)` (`Z₂³`, 8 states) with additional semantic coordinates such as order-dependence `b3` (`Z₂⁴`, 16 states). | `ORIGINAL_DEFINITION` | `[FRAME]` | Program formalization |
| `HI-DEF-020` | **Static Conjunction Monotonicity Obstruction** | Theorem that under static single-formula conjunction, `¬ BaseSat ∧ JointSat` (`SHADOW_PARADOX` / `MIRROR_PARADOX`) is unreachable; reaching them requires generational/evolutionary evaluation over distinct candidates. | `FORMALLY_VERIFIED_RESULT` | `[FORM]` | `ParadoxFoundations.lean` |

## Terms with more than one recorded meaning

Sources are public repositories, listed with commits in
[`provenance/EXISTING_RESEARCH.md`](provenance/EXISTING_RESEARCH.md). How the uses relate has not been decided.

**Intellidynamics**

1. The certified-intellidynamics fragment in
   [`metamathethicology`](https://github.com/TimeLordRaps/metamathethicology) (`certified_intellidynamics.py`,
   `docs/certified-intellidynamics/`): a finite, proof-carrying fragment with an ACCEPTED / REJECTED / UNKNOWN
   checker. Its own summary says it is not a universal agent-safety theorem.
2. The [`intellidynamics`](https://github.com/TimeLordRaps/intellidynamics) repository: a literature synthesis.

The second use does not replace the first.

**Will**

1. Owner form, six components: `W_a(t) = <P_a(t), N_a(t), F_a(t), I_a(t), V_a(t), R_a(t)>` (evidential past,
   present verification and agency, future attractor, conserved agency structure, contextual adaptation,
   coherence relations).
2. Current [`hyperethics`](https://github.com/TimeLordRaps/hyperethics) L2: will is time x relation x
   invariance, each will a point. The six-entry records remain as `hyperethics.legacy_will`.

Neither the operational will `W` (`AID-DEF-008`) nor the will `w` of the minimal RVO model (`RVO-DEF-002`; a scalar,
and a vector in its round 5) is either of these.

**Symbols `V`, `F`, `I`**

| Symbol | In the six-component will | In the programme specification |
|---|---|---|
| `V` | contextual adaptation | valence |
| `F` | future attractor | governing transition dynamics |
| `I` | conserved agency structure | cognitive capacity vector |
