import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "nth_from_end.py"
)
spec = importlib.util.spec_from_file_location("nth_from_end", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["nth_from_end"] = mod
spec.loader.exec_module(mod)

nth_from_end = mod.nth_from_end

def test_nth():
    head = ListNode.from_list([1, 2, 3, 4, 5])
    assert nth_from_end(head, 2).val == 4
