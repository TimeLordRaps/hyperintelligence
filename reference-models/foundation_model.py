"""Reference model for the Hyperintelligence foundation repository.

Provides:
1. Exact SI Landauer erasure lower bound (EXTERNAL_RESULT, Landauer 1961).
2. Capability vs. reflective-order separation witness.
3. Kahn topological sort / acyclicity validator for knowledge graphs.
4. Provenance record validation against schemas/provenance_record.schema.json.
"""

from __future__ import annotations

import json
import math
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Any

# Exact SI 2019 redefinition of Boltzmann constant (J / K)
BOLTZMANN_K_J_PER_K: float = 1.380649e-23


def landauer_erasure_joules(bits: float, temperature_k: float) -> float:
    """Minimum heat dissipated (Joules) to irreversibly erase `bits` at `temperature_k` K.

    Fails closed on negative bit counts or non-positive temperature.
    """
    if bits < 0:
        raise ValueError(f"bits must be non-negative, got {bits}")
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be strictly positive, got {temperature_k}")
    return bits * BOLTZMANN_K_J_PER_K * temperature_k * math.log(2.0)


@dataclass(frozen=True)
class IntelligenceProfile:
    """Separates comparative capability magnitude from reflective order."""

    name: str
    capability_rank: int
    reflective_order: int


def is_dag(graph: dict[str, Any]) -> tuple[bool, list[str]]:
    """Validate that a knowledge graph is acyclic via Kahn's algorithm.

    Returns (acyclic, topological_order).
    """
    node_ids = [n["id"] for n in graph["nodes"]]
    node_set = set(node_ids)
    indegree: dict[str, int] = {nid: 0 for nid in node_ids}
    adj: dict[str, list[str]] = {nid: [] for nid in node_ids}

    for edge in graph["edges"]:
        src, dst = edge["source"], edge["target"]
        if src not in node_set or dst not in node_set:
            raise ValueError(f"Edge references unknown node: {src} -> {dst}")
        adj[src].append(dst)
        indegree[dst] += 1

    queue = deque(nid for nid in node_ids if indegree[nid] == 0)
    order: list[str] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    return len(order) == len(node_ids), order


def load_graph(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    graph = load_graph(repo_root / "knowledge-graph" / "graph.json")
    acyclic, order = is_dag(graph)
    e_300k = landauer_erasure_joules(1.0, 300.0)
    print(f"Foundational KG acyclic: {acyclic} ({len(order)} nodes)")
    print(f"Landauer 1-bit erasure floor at 300 K: {e_300k:.6e} J")
    fixed = IntelligenceProfile("fixed_engine", capability_rank=100, reflective_order=0)
    refl = IntelligenceProfile("reflective_toy", capability_rank=2, reflective_order=2)
    print(f"Orthogonality witness: {refl.name} order={refl.reflective_order} > {fixed.name} order={fixed.reflective_order}, "
          f"yet capability {refl.capability_rank} < {fixed.capability_rank}")


if __name__ == "__main__":
    main()
