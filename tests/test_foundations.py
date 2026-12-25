import importlib.util
import json
import math
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location(
    "foundation_model", REPO_ROOT / "reference-models" / "foundation_model.py"
)
fm = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = fm
spec.loader.exec_module(fm)


def test_landauer_bound_300k():
    val = fm.landauer_erasure_joules(1.0, 300.0)
    expected = 1.380649e-23 * 300.0 * math.log(2.0)
    assert math.isclose(val, expected, rel_tol=1e-12)
    assert math.isclose(fm.landauer_erasure_joules(0.0, 300.0), 0.0, abs_tol=0.0)


def test_landauer_fails_closed():
    with pytest.raises(ValueError):
        fm.landauer_erasure_joules(-1.0, 300.0)
    with pytest.raises(ValueError):
        fm.landauer_erasure_joules(1.0, 0.0)
    with pytest.raises(ValueError):
        fm.landauer_erasure_joules(1.0, -5.0)


def test_knowledge_graph_is_dag():
    graph = fm.load_graph(REPO_ROOT / "knowledge-graph" / "graph.json")
    acyclic, order = fm.is_dag(graph)
    assert acyclic is True
    assert len(order) == len(graph["nodes"])


def test_cycle_detection_catches_cycle():
    cyclic = {
        "nodes": [{"id": "A"}, {"id": "B"}],
        "edges": [{"source": "A", "target": "B"}, {"source": "B", "target": "A"}],
    }
    acyclic, order = fm.is_dag(cyclic)
    assert acyclic is False
    assert len(order) < 2


def test_provenance_schema_valid_json_and_example():
    schema = json.loads(
        (REPO_ROOT / "schemas" / "provenance_record.schema.json").read_text(encoding="utf-8")
    )
    assert schema["type"] == "object"
    allowed = set(schema["properties"]["provenance_classes"]["items"]["enum"])
    assert "ORIGINAL_DEFINITION" in allowed
    assert "FORMALLY_VERIFIED_RESULT" in allowed
    assert "NEGATIVE_RESULT" in allowed

    jsonschema = pytest.importorskip("jsonschema")
    sample = {
        "id": "HI-DEF-003",
        "title": "Hyperintelligence provisional definition",
        "provenance_classes": ["ORIGINAL_DEFINITION"],
        "epistemic_tag": "[FRAME]",
        "status": "PROPOSED",
        "human_contributors": ["Tyler Roost"],
        "ai_contributors": ["AI research assistant"],
        "date_recorded": "2026-12-25",
        "dependencies": ["HI-ONT-001"],
    }
    jsonschema.validate(instance=sample, schema=schema)

    bad = dict(sample, id="INVALID")
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(instance=bad, schema=schema)


def test_lean_file_has_no_sorry():
    lean_src = (REPO_ROOT / "formal" / "lean" / "HyperintelligenceFoundations.lean").read_text(
        encoding="utf-8"
    )
    assert "theorem capability_not_order_monotone" in lean_src
    assert "\nsorry" not in lean_src and " sorry" not in lean_src


def test_paradox_lean_file_has_theorems_and_no_sorry():
    lean_src = (REPO_ROOT / "formal" / "lean" / "ParadoxFoundations.lean").read_text(
        encoding="utf-8"
    )
    for thm in (
        "theorem lawvere_fixed_point",
        "theorem no_surjection_to_bool_predicates",
        "theorem curry_explosion",
        "theorem static_conjunction_monotonicity_obstruction",
        "theorem generational_escape_witness",
        "theorem unconstrained_laundering_possible",
        "theorem guarded_gate_blocks_laundering",
    ):
        assert thm in lean_src
    assert "\nsorry" not in lean_src and " sorry" not in lean_src
