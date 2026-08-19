"""
Tests for mother_vertex.

A **mother vertex** in a directed graph is a vertex v such that every other
vertex u is reachable from v (there is a directed path v -> ... -> u).

Input uses the shared `Graph` class (adjacency list, directed by default):
  - Graph.from_edges([(u, v), ...]) adds directed edges u -> v
  - find_mother_vertex(g) returns the mother vertex index, or -1 if none exists

When present, return that vertex's index; return -1 if no vertex reaches all others.

Diagram convention: arrows (->, -->, v) show edge direction from tail to head.
"""
import importlib.util
import sys
from pathlib import Path

import pytest

from shared.graph import Graph

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "mother_vertex.py"
)
spec = importlib.util.spec_from_file_location("mother_vertex", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["mother_vertex"] = mod
spec.loader.exec_module(mod)

find_mother_vertex = mod.find_mother_vertex


def test_mother_vertex_at_source():
    # Edges: 0->1, 0->2, 1->2, 2->3
    # 0 reaches 1, 2, and 3; no other vertex reaches everyone.
    #       1
    #       ^
    #       |
    #   0 --+--> 2 ---> 3
    g = Graph.from_edges([(0, 1), (0, 2), (1, 2), (2, 3)])
    assert find_mother_vertex(g) == 0


def test_mother_vertex_not_zero():
    # Edges: 1->0, 1->2, 1->3
    # 1 is the only vertex that can reach 0, 2, and 3.
    #        +---> 0
    #        |
    #        +---> 2
    #        |
    #   1 ---+---> 3
    g = Graph.from_edges([(1, 0), (1, 2), (1, 3)])
    assert find_mother_vertex(g) == 1


def test_mother_vertex_linear_chain():
    # Edges: 0->1, 1->2, 2->3
    # In a chain, only the first node reaches all others.
    #   0 ---> 1 ---> 2 ---> 3
    g = Graph.from_edges([(0, 1), (1, 2), (2, 3)])
    assert find_mother_vertex(g) == 0


def test_mother_vertex_diamond():
    # Edges: 0->1, 0->2, 1->3, 2->3
    # Paths merge at 3; only 0 can reach every node.
    #         0
    #        / \
    #       v   v
    #       1   2
    #        \ /
    #         v
    #         3
    g = Graph.from_edges([(0, 1), (0, 2), (1, 3), (2, 3)])
    assert find_mother_vertex(g) == 0


def test_two_nodes_only_source_is_mother():
    # Edges: 0->1
    # 0 reaches 1, but 1 cannot reach 0.
    #   0 ---> 1
    g = Graph.from_edges([(0, 1)])
    assert find_mother_vertex(g) == 0


def test_no_mother_vertex_disconnected():
    # Edges: 0->1, 2->3  (two separate components)
    # No single start point reaches all vertices.
    #   0 ---> 1       2 ---> 3
    g = Graph.from_edges([(0, 1), (2, 3)])
    assert find_mother_vertex(g) == -1


def test_no_mother_vertex_converging_paths():
    # Edges: 0->1, 1->2, 3->2
    # 0 reaches {0,1,2} but not 3; 3 reaches {2,3} but not 0 or 1.
    #   0 ---> 1 ---> 2
    #                 ^
    #                 |
    #                 3
    g = Graph.from_edges([(0, 1), (1, 2), (3, 2)])
    assert find_mother_vertex(g) == -1


def test_no_mother_vertex_inward_star():
    # Edges: 1->0, 2->0, 3->0
    # Every edge points into 0, so 0 cannot reach 1, 2, or 3.
    #   1 ---\
    #   2 ----+--> 0
    #   3 ---/
    g = Graph.from_edges([(1, 0), (2, 0), (3, 0)])
    assert find_mother_vertex(g) == -1


def test_no_mother_vertex_cycle_with_unreachable_node():
    # Edges: 0->1, 1->0, 2->3  (two separate components)
    # Vertices 0 and 1 only reach each other; 2 and 3 are unreachable from them.
    #   0 <---> 1       2 ---> 3
    g = Graph.from_edges([(0, 1), (1, 0), (2, 3)])
    assert find_mother_vertex(g) == -1


@pytest.mark.xfail(
    raises=ValueError,
    reason="Mother vertex is only defined for directed graphs",
)
def test_no_mother_vertex_undirected_graph():
    # Edges: 0-1, 0-2, 1-2 (undirected — each pair works both ways)
    # The mother-vertex algorithm applies to directed graphs only.
    #        1
    #       / \
    #      0---2
    g = Graph.from_edges([(0, 1), (0, 2), (1, 2)], directed=False)
    find_mother_vertex(g)