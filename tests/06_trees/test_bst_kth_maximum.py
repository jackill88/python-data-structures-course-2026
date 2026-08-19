import importlib.util
import sys
from pathlib import Path

from shared.tree import TreeNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "06_trees"
    / "challenges"
    / "bst_kth_maximum.py"
)
spec = importlib.util.spec_from_file_location("bst_kth_maximum", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["bst_kth_maximum"] = mod
spec.loader.exec_module(mod)

kth_maximum = mod.kth_maximum


# def test_kth_max():
#     root = TreeNode.from_level_order([4, 2, 6, 1, 3, 5, 7])
#     assert kth_maximum(root, 2) == 6

# def test_kth_max_none():
#     assert kth_maximum(None, 2) is None

def test_kth_maximum_2():
    root = TreeNode.from_level_order([4, 2, 6, 1, 3, 5, 7])
    # assert kth_maximum(root, 2) == 6
    # assert kth_maximum(root, 3) == 5
    assert kth_maximum(root, 4) == 4
    assert kth_maximum(root, 5) == 3
    assert kth_maximum(root, 6) == 2
    assert kth_maximum(root, 7) == 1

