import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "remove_duplicates_hash.py"
)
spec = importlib.util.spec_from_file_location("remove_duplicates_hash", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["remove_duplicates_hash"] = mod
spec.loader.exec_module(mod)

remove_duplicates_hash = mod.remove_duplicates_hash


def test_remove_dups_hash():
    head = ListNode.from_list([1, 2, 1, 3, 2])
    assert remove_duplicates_hash(head).to_list() == [1, 2, 3]
