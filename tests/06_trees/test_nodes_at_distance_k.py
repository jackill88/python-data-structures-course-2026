import importlib.util
import sys
from pathlib import Path

from shared.tree import TreeNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "06_trees"
    / "challenges"
    / "nodes_at_distance_k.py"
)
spec = importlib.util.spec_from_file_location("nodes_at_distance_k", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["nodes_at_distance_k"] = mod
spec.loader.exec_module(mod)

nodes_at_distance = mod.nodes_at_distance


def test_nodes_at_k():
    root = TreeNode.from_level_order([1, 2, 3, 4, 5, None, 6])
    assert sorted(nodes_at_distance(root, 2)) == [4, 5, 6]
