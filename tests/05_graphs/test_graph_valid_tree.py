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
    assert is_valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True
    assert is_valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
