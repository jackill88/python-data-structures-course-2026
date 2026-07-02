import importlib.util
import sys
from pathlib import Path

from shared.graph import Graph

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "detect_cycle_directed.py"
)
spec = importlib.util.spec_from_file_location("detect_cycle_directed", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["detect_cycle_directed"] = mod
spec.loader.exec_module(mod)

has_cycle_directed = mod.has_cycle_directed

def test_cycle_directed():
    g = Graph.from_edges([(0, 1), (1, 2), (2, 0)])
    assert has_cycle_directed(g) is True
    g2 = Graph.from_edges([(0, 1), (1, 2)])
    assert has_cycle_directed(g2) is False
