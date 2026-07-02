import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "reverse_linked_list.py"
)
spec = importlib.util.spec_from_file_location("reverse_linked_list", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["reverse_linked_list"] = mod
spec.loader.exec_module(mod)

reverse = mod.reverse

def test_reverse():
    head = ListNode.from_list([1, 2, 3])
    assert reverse(head).to_list() == [3, 2, 1]
