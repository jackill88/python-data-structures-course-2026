import importlib.util
import sys
from pathlib import Path

from shared.graph import Graph

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "remove_edge_directed.py"
)
spec = importlib.util.spec_from_file_location("remove_edge_directed", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["remove_edge_directed"] = mod
spec.loader.exec_module(mod)

remove_edge = mod.remove_edge

def test_remove_edge():
    g = Graph.from_edges([(0, 1), (1, 2)])
    assert remove_edge(g, 0, 1) is True
    assert 1 not in g.adj[0]
