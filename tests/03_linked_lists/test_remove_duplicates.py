import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "remove_duplicates.py"
)
spec = importlib.util.spec_from_file_location("remove_duplicates", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["remove_duplicates"] = mod
spec.loader.exec_module(mod)

remove_duplicates = mod.remove_duplicates

def test_remove_dups():
    head = ListNode.from_list([1, 1, 2, 3, 3])
    assert remove_duplicates(head).to_list() == [1, 2, 3]
