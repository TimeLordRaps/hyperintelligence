# Epistemic & Provenance Policy

This policy is shared across `hyperintelligence`, `intellidynamics`, and `advanced-intellidynamics`.

## 1. Provenance vs. Evidential Status

Intellectual origin and evidential status are tracked **separately**. An original conjecture may later be formally proved; an external published result may fail replication; a formally verified theorem may rest on empirically false assumptions.

### Allowed Provenance Classifications

Every substantive research record uses one or more of:

- `EXTERNAL_DEFINITION`
- `EXTERNAL_RESULT`
- `EXTERNAL_HYPOTHESIS`
- `LITERATURE_SYNTHESIS`
- `ORIGINAL_DEFINITION`
- `ORIGINAL_HYPOTHESIS`
- `ORIGINAL_CONJECTURE`
- `ORIGINAL_CONSTRUCTION`
- `ORIGINAL_THEOREM`
- `FORMALLY_VERIFIED_RESULT`
- `EMPIRICAL_FINDING`
- `REPLICATION`
- `FAILED_REPLICATION`
- `NEGATIVE_RESULT`
- `NORMATIVE_ARGUMENT`
- `ANALOGY`
- `SPECULATION`
- `OPEN_PROBLEM`

### Epistemic Tags (Sibling Family Convention)

Preserving the convention from public sibling repositories `hypermath`, `hyperethics`, and `hyperdynamics`:

| Tag | Meaning |
|---|---|
| `[FORM]` | Checked exactly / formally derived from explicit stated axioms (with no hidden `sorry` for Lean claims) |
| `[FRAME]` | Holds within explicitly stated definitions, models, or finite assumptions; not claimed universal |
| `[OPEN]` | Unresolved obligation, missing bridge, or unestablished proposition |
| `[HYPER]` | Proposed cross-level research direction; not an established conclusion |

## 2. Attribution Rules

- Record both **human** and **AI** contributors accurately. Do not attribute agent-generated prose, code, or formalizations solely to the human author.
- Preserve original author definitions and ancestry; never overwrite prior definitions silently.
- Do **not** publish private conversation transcripts, private datasets, credentials, local filesystem paths, or private/unpublished repository material.

## 3. Identifier Stability

| Repository | Prefix Pattern |
|---|---|
| `hyperintelligence` | `HI-ONT-`, `HI-DEF-`, `HI-MATH-`, `HI-LOG-`, `HI-PHYS-`, `HI-ETH-`, `HI-OPEN-` |
| `intellidynamics` | `ID-LIT-`, `ID-DEF-`, `ID-MOD-`, `ID-EMP-`, `ID-OPEN-` |
| `advanced-intellidynamics` | `AID-DEF-`, `AID-HYP-`, `AID-CONJ-`, `AID-CONST-`, `AID-THM-`, `AID-EXP-`, `AID-NEG-`, `AID-ETH-`, `AID-OPEN-` |

## 4. Machine Validation

All structured provenance records conform to `schemas/provenance_record.schema.json`.
