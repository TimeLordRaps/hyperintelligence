# Hyperphysics Constraints (`HI-PHYS-001`)

- **Provenance:** `LITERATURE_SYNTHESIS`, `EXTERNAL_DEFINITION`
- **Epistemic Tag:** `[FRAME]`
- **Sibling Reference:** [`TimeLordRaps/hyperphysics`](https://github.com/TimeLordRaps/hyperphysics) (named laws, validity conditions, failure modes, `Transport`/`Warrant` contract).

## Physical Realizability Principles

1. **Dimensional homogeneity.** Physical quantities carry SI units; dimensionless mathematical abstractions do **not** inherit physical units (`HI-DEF-014`).
2. **Landauer erasure bound (`EXTERNAL_RESULT`).** Erasing 1 bit of information in a system coupled to a thermal reservoir at temperature $T$ requires dissipating at least $E_{\min} = k_B T \ln 2$ of energy as heat, where $k_B = 1.380649 \times 10^{-23}\,\text{J}\cdot\text{K}^{-1}$ (exact SI definition).
3. **Resource bounds.** Real intelligent systems operate under finite energy, memory, latency, bandwidth, and thermal dissipation constraints. Modifying governing operators incurs physical computation cost that must be accounted for separately from base inference cost.
4. **No unjustified conservation claims.** Intelligence, will, consciousness, and valence are **not** assumed to be physical forces or conserved quantities.
5. **Analogy vs. equivalence.** Thermodynamic or electrophysical metaphors require explicit `Transport` declarations specifying what does *not* transport (following `TimeLordRaps/hyperphysics`).

## Operational Check

`reference-models/foundation_model.py` provides an SI-typed `landauer_erasure_joules(bits, temperature_k)` helper that fails closed on negative bits or non-positive temperature.
