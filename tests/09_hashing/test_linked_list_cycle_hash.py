import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "linked_list_cycle_hash.py"
)
spec = importlib.util.spec_from_file_location("linked_list_cycle_hash", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["linked_list_cycle_hash"] = mod
spec.loader.exec_module(mod)

has_cycle_hash = mod.has_cycle_hash


def test_cycle_hash():
    a = ListNode(1)
    b = ListNode(2)
    a.next = b
    b.next = a
    assert has_cycle_hash(a) is True
