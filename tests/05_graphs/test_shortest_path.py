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

def test_shortest():
    g = Graph.from_edges([(0, 1), (1, 2), (0, 2)], directed=False)
    assert shortest_path(g, 0, 2) == [0, 2]
