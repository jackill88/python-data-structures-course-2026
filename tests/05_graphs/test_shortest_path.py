"""
Tests for shortest_path.

Returns the shortest path from `src` to `dst` in an **unweighted** graph
(fewest edges). Uses the shared `Graph` class:

  - Graph.from_edges([(u, v), ...], directed=False) — undirected edges
  - Graph.from_edges([(u, v), ...]) — directed edges (default)
  - shortest_path(g, src, dst) -> list of vertices, or None if no path exists

Diagram convention: undirected edges shown as --- ; directed edges as ---> .
"""
import importlib.util
import sys
from pathlib import Path

from shared.graph import Graph

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "shortest_path.py"
)
spec = importlib.util.spec_from_file_location("shortest_path", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["shortest_path"] = mod
spec.loader.exec_module(mod)

shortest_path = mod.shortest_path


def test_shortest_prefers_direct_edge():
    # Edges: 0-1, 1-2, 0-2  (undirected)
    # Direct route 0---2 beats going through 1.
    #   0 --- 2
    #   |
    #   1
    g = Graph.from_edges([(0, 1), (1, 2), (0, 2)], directed=False)
    assert shortest_path(g, 0, 2) == [0, 2]


def test_shortest_linear_chain():
    # Edges: 0-1, 1-2, 2-3  (undirected)
    # Only one route; must visit every intermediate node.
    #   0 --- 1 --- 2 --- 3
    g = Graph.from_edges([(0, 1), (1, 2), (2, 3)], directed=False)
    assert shortest_path(g, 0, 3) == [0, 1, 2, 3]


def test_shortest_same_source_and_destination():
    # Edges: 0-1  (undirected)
    # Trivial path: already at the destination.
    #   0 --- 1
    g = Graph.from_edges([(0, 1)], directed=False)
    assert shortest_path(g, 0, 0) == [0]


def test_shortest_no_path():
    # Edges: 0-1, 2-3  (undirected, two disconnected components)
    #   0 --- 1       2 --- 3
    g = Graph.from_edges([(0, 1), (2, 3)], directed=False)
    assert shortest_path(g, 0, 3) is None


def test_shortest_diamond_two_equal_paths():
    # Edges: 0-1, 0-2, 1-3, 2-3  (undirected)
    # Two shortest paths of length 2: 0-1-3 and 0-2-3.
    #         0
    #        / \
    #       1   2
    #        \ /
    #         3
    g = Graph.from_edges([(0, 1), (0, 2), (1, 3), (2, 3)], directed=False)
    path = shortest_path(g, 0, 3)
    assert path in ([0, 1, 3], [0, 2, 3])
    assert len(path) == 3


def test_shortest_directed_forward():
    # Edges: 0->1, 1->2  (directed)
    #   0 ---> 1 ---> 2
    g = Graph.from_edges([(0, 1), (1, 2)])
    assert shortest_path(g, 0, 2) == [0, 1, 2]


def test_shortest_directed_no_reverse_path():
    # Edges: 0->1, 1->2  (directed)
    # Cannot travel upstream against edge direction.
    #   0 ---> 1 ---> 2   (no path from 2 back to 0)
    g = Graph.from_edges([(0, 1), (1, 2)])
    assert shortest_path(g, 2, 0) is None
