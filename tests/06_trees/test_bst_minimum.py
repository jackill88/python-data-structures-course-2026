import importlib.util
import sys
from pathlib import Path

from shared.tree import TreeNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "06_trees"
    / "challenges"
    / "bst_minimum.py"
)
spec = importlib.util.spec_from_file_location("bst_minimum", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["bst_minimum"] = mod
spec.loader.exec_module(mod)

find_minimum = mod.find_minimum


def test_bst_min():
    root = TreeNode.from_level_order([4, 2, 6, 1, 3])
    assert find_minimum(root) == 1
