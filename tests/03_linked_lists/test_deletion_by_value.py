import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "deletion_by_value.py"
)
spec = importlib.util.spec_from_file_location("deletion_by_value", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["deletion_by_value"] = mod
spec.loader.exec_module(mod)

delete_by_value = mod.delete_by_value

def test_delete():
    head = ListNode.from_list([1, 2, 3, 2])
    head = delete_by_value(head, 2)
    assert head.to_list() == [1, 3, 2]
