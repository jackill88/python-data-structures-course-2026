import importlib.util
import sys
from pathlib import Path

from shared.graph import Graph

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "05_graphs"
    / "challenges"
    / "path_exists.py"
)
spec = importlib.util.spec_from_file_location("path_exists", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["path_exists"] = mod
spec.loader.exec_module(mod)

path_exists = mod.path_exists

def test_path():
    g = Graph.from_edges([(0, 1), (1, 2)], directed=False)
    assert path_exists(g, 0, 2) is True
    assert path_exists(g, 2, 0) is True
