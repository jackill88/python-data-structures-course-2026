import importlib.util
import sys
from pathlib import Path

from shared.graph import Graph

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "count_edges_undirected.py"
)
spec = importlib.util.spec_from_file_location("count_edges_undirected", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["count_edges_undirected"] = mod
spec.loader.exec_module(mod)

count_edges = mod.count_edges

def test_count_edges():
    g = Graph.from_edges([(0, 1), (1, 2), (2, 0)], directed=False)
    assert count_edges(g) == 3
