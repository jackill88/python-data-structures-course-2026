import importlib.util
import sys
from pathlib import Path

from shared.tree import TreeNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "06_trees"
    / "challenges"
    / "bst_ancestors.py"
)
spec = importlib.util.spec_from_file_location("bst_ancestors", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["bst_ancestors"] = mod
spec.loader.exec_module(mod)

find_ancestors = mod.find_ancestors


def test_ancestors():
    root = TreeNode.from_level_order([6, 2, 8, 1, 4, 7, 9])
    assert find_ancestors(root, 4) == [6, 2]
