import importlib.util
import sys
from pathlib import Path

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

def test_mother():
    g = Graph.from_edges([(0, 1), (0, 2), (1, 2), (2, 3)])
    assert find_mother_vertex(g) == 0
