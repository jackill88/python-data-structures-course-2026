import importlib.util
import sys
from pathlib import Path

from shared.graph import Graph

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "breadth_first_search.py"
)
spec = importlib.util.spec_from_file_location("breadth_first_search", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["breadth_first_search"] = mod
spec.loader.exec_module(mod)

bfs = mod.bfs

def test_bfs():
    g = Graph.from_edges([(0, 1), (0, 2), (1, 3)], directed=False)
    result = bfs(g, 0)
    assert result[0] == 0
    assert set(result) == {0, 1, 2, 3}
