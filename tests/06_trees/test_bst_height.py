import importlib.util
import sys
from pathlib import Path

from shared.tree import TreeNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "06_trees"
    / "challenges"
    / "bst_height.py"
)
spec = importlib.util.spec_from_file_location("bst_height", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["bst_height"] = mod
spec.loader.exec_module(mod)

height = mod.height


def test_height():
    root = TreeNode.from_level_order([4, 2, 6, 1, 3])
    assert height(root) == 2 # edges!
    assert height(None) == -1 # edges!
