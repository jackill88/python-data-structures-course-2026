import importlib.util
import sys
from pathlib import Path

from shared.linked_list import ListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "middle_of_linked_list.py"
)
spec = importlib.util.spec_from_file_location("middle_of_linked_list", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["middle_of_linked_list"] = mod
spec.loader.exec_module(mod)

find_middle = mod.find_middle

def test_middle():
  head = ListNode.from_list([1, 2, 3, 4, 5])
  assert find_middle(head).val == 3
  head = ListNode.from_list([1, 2, 3, 4])
  assert find_middle(head).val == 3
