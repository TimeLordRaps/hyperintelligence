# Existing research this package connects to (public sources only)

Compiled 2026-12-25 by Claude (AI) from Tyler Roost's public GitHub repositories, read at the
commits listed. Everything in this file comes from public material and is safe to place in a
public repository.

Epistemic status of each line: OBSERVED means read in the repository at that commit by the
compiler of this file; INFERRED is marked as such. Definitions are quoted or closely paraphrased
from the owner's text and are not reinterpreted.

## Repositories read

| Repository | Commit | Commit date | Licence | Lean toolchain |
|---|---|---|---|---|
| TimeLordRaps/metamathethicology | 272a3e5 | 2026-10-20 | Apache-2.0 | none in tree |
| TimeLordRaps/hyperethics | 4dc3c68 | 2026-12-25 | Apache-2.0 | leanprover/lean4:v4.14.0, no Mathlib |
| TimeLordRaps/ordinatics | a778534 | 2026-12-18 | Apache-2.0 | leanprover/lean4:v4.14.0 |
| TimeLordRaps/hypermath | 81408bd | 2026-12-17 | Apache-2.0 | leanprover/lean4:v4.14.0 |
| TimeLordRaps/hyperlogic | 81987c0 | 2026-10-20 | Apache-2.0 | none in tree |
| TimeLordRaps/hyperphysics | 66a86b9 | 2026-10-20 | Apache-2.0 | none in tree |

Only the default branch of each was read (shallow clone). Other branches, pull requests and
history were not.

## Findings that bear on the three new repositories

1. **Hypermath, Hyperlogic, Hyperphysics and Hyperethics already exist as public repositories.**
   (OBSERVED.) The programme specification says not to create separate repositories for the first
   three; they are already there and should be linked, not recreated. Each README states narrow
   claims: Hyperlogic reports "one `turn`-based L0 triangle and one discharged graduation criterion
   out of five"; Hyperphysics describes itself as "a citation and transport surface for named
   physical-law forms" whose limits "do not validate a transported analogy or supply new physics".
   A Hyperintelligence README that describes them should not claim more than they do.

2. **"Intellidynamics" already has a defined, implemented meaning in the owner's work: the
   certified-intellidynamics fragment.** (OBSERVED.)
   `metamathethicology/src/metamathethicology/certified_intellidynamics.py`, with
   `docs/certified-intellidynamics/FINAL_REPORT.md` and `SEMANTIC_CONCORDANCE.md`. Its own summary:
   "A finite, proof-carrying intellidynamics fragment ... not a universal agent-safety theorem."
   It contains: a closed world of named contexts and peers; an update checker returning
   ACCEPTED, REJECTED or UNKNOWN, where UNKNOWN cannot authorize; a stable "no forbidden effect"
   property; recovery kernels over three control states with a well-founded lexicographic rank
   written `omega*k+n` and represented by an Ordinatics ordinal; a refuted K1/K2 switching loop;
   operational rollback that keeps persistent effects. A Lean 4.14.0 model of the fragment is
   preserved, outside the active build, in `hypermath/archive/certified-38-clause-wip/`, with a
   status note saying promotion needs a port to the current 44-clause stack.
   The new `intellidynamics` repository is specified as a literature synthesis. The name therefore
   needs an explicit statement of how the new use relates to the existing fragment, so that the
   earlier meaning is not overwritten.

3. **Will has two recorded forms.** (OBSERVED.)
   - Owner form, six components: `W_a(t) = <P_a(t), N_a(t), F_a(t), I_a(t), V_a(t), R_a(t)>`
     with P evidential past or trace, N present/live verification and agency, F future attractor
     or protected direction, I conserved agency structure, V contextual adaptation, R coherence
     relations. The concordance marks these USER-STATED and says the coherence functional `C(W)`
     remains open.
   - Hyperethics L2, current: "Will is Time x Relation x Invariance", adopted in pull request 3
     on 2026-12-13; "Each will is a point, not a six-entry state vector." The six-entry
     quantitative records remain as `hyperethics.legacy_will`, with no automatic conversion.
   - Metamathethicology still imports `hyperethics.will.Component` at a pinned commit.
   Any "evolving will" formalism in Advanced Intellidynamics has to say which of these it means.

4. **Symbol clash.** (OBSERVED.) In the owner form `V` is contextual adaptation, `F` the future
   attractor and `I` conserved agency. In the programme specification `V` is valence, `F` the
   governing transition dynamics and `I` the cognitive capacity vector. The terminology registry
   should carry both readings with their sources.

5. **Ordinatics.** (OBSERVED.) "Exact ordinal arithmetic, symbolic value operations, and bounded
   typed satisfaction for Python", companion to the paper "Ordinal Arithmetic: An Ordinal-First
   Metalanguage Approach to Definable Arithmetic Truth" by Tyler Roost; represented ordinals are
   strictly below `omega**omega`. The recovery rank of item 2 uses it. The recovery statements in
   `formal/lean/RVO/Recovery.lean` of this package use plain pairs of natural numbers, not the
   Ordinatics library; they are compatible in shape and prove nothing about Ordinatics.

6. **Hyperethics and patienthood.** (OBSERVED.) `docs/compassion_geometry.md` and
   `docs/collective_moral_agency.md` treat `Recipient.patienthood` as a supplied finding,
   independent of the agent's conduct, that missing evidence cannot be converted into. The
   specification's Principle of Sufficient Moral Patienthood is a new normative proposal relative
   to that text; nothing in this package argues for or against it.

7. **Conventions worth inheriting.** (OBSERVED.) Apache-2.0 throughout; Lean 4.14.0 with no
   library dependency; READMEs that open with what is and is not established; explicit
   OBSERVED / USER-STATED / UNKNOWN style status words; an axiom audit for Lean results. This
   package follows the Lean and audit conventions. It does not choose a licence for the new
   repositories: that is the owner's decision.

## Not found

No public repository named `hyperintelligence`, `intellidynamics` or `advanced-intellidynamics`
was visible to the compiler's account listing on 2026-12-25 (first 200 repositories plus a name
search). That is a statement about what the listing showed, not proof that none exists.

No text using the terms "endogenous valence", "reinforcement currents" or "valenced
mesa-optimization" was found in the six repositories at the commits above (case-insensitive
whole-word search for "valence", and searches for "mesa-optim", "reinforcement current" and
"endogenous": no hits). The word "hyperintelligence" does not occur in them either. The specification appears to be the first
written source for them among the material read. Their date of conception is therefore recorded
as "on or before 2026-12-25, source: programme specification", pending the owner's correction.
