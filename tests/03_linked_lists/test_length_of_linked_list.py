import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "length_of_linked_list.py"
)
spec = importlib.util.spec_from_file_location("length_of_linked_list", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["length_of_linked_list"] = mod
spec.loader.exec_module(mod)

length = mod.length

def test_length():
    assert length(None) == 0
    assert length(ListNode.from_list([1, 2, 3])) == 3
