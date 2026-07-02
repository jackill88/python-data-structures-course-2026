import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "linked_list_cycle.py"
)
spec = importlib.util.spec_from_file_location("linked_list_cycle", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["linked_list_cycle"] = mod
spec.loader.exec_module(mod)

has_cycle = mod.has_cycle

def test_cycle():
    a = ListNode(1)
    b = ListNode(2)
    c = ListNode(3)
    a.next = b
    b.next = c
    c.next = b
    assert has_cycle(a) is True
    assert has_cycle(ListNode.from_list([1, 2])) is False
