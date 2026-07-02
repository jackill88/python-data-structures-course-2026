import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "union_intersection_hash.py"
)
spec = importlib.util.spec_from_file_location("union_intersection_hash", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["union_intersection_hash"] = mod
spec.loader.exec_module(mod)

union_intersection_hash = mod.union_intersection_hash


def test_ui_hash():
    h1 = ListNode.from_list([1, 2, 3])
    h2 = ListNode.from_list([2, 3, 4])
    u, i = union_intersection_hash(h1, h2)
    assert u == {1, 2, 3, 4}
    assert i == {2, 3}
