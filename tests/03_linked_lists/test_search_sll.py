import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "search_sll.py"
)
spec = importlib.util.spec_from_file_location("search_sll", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["search_sll"] = mod
spec.loader.exec_module(mod)

search = mod.search

def test_search():
    head = ListNode.from_list([1, 2, 3])
    assert search(head, 2) is True
    assert search(head, 9) is False
