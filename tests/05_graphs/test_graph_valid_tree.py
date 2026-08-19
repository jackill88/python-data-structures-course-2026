"""
Tests for graph_valid_tree.

Input format (edge list):
  - n: number of nodes labeled 0 .. n-1 (vertices exist even if not mentioned in edges)
  - edges: list of undirected pairs [u, v] — each pair is one edge between u and v

A valid tree on n nodes must be connected, acyclic, and have exactly n - 1 edges.
"""
import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "graph_valid_tree.py"
)
spec = importlib.util.spec_from_file_location("graph_valid_tree", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["graph_valid_tree"] = mod
spec.loader.exec_module(mod)

is_valid_tree = mod.is_valid_tree


def test_valid_tree():
    # Valid tree (n=5, 4 edges = n-1), connected and acyclic:
    #     2   3
    #      \ /
    #       0
    #       |
    #       1
    #       |
    #       4
    assert is_valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True

    # Invalid: 5 edges (one too many) and a cycle 1-2-3-1:
    #       0
    #       |
    #   4---1---2
    #       | /
    #       3
    assert is_valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
