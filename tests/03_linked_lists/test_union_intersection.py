import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "union_intersection.py"
)
spec = importlib.util.spec_from_file_location("union_intersection", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["union_intersection"] = mod
spec.loader.exec_module(mod)

union_and_intersection = mod.union_and_intersection

def test_union_intersection():
    h1 = ListNode.from_list([1, 2, 3])
    h2 = ListNode.from_list([2, 3, 4])
    u, i = union_and_intersection(h1, h2)
    assert u == {1, 2, 3, 4}
    assert i == {2, 3}
