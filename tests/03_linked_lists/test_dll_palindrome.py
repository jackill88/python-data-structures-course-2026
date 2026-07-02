import importlib.util
import sys
from pathlib import Path

from shared.linked_list import DoublyListNode

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "dll_palindrome.py"
)
spec = importlib.util.spec_from_file_location("dll_palindrome", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["dll_palindrome"] = mod
spec.loader.exec_module(mod)

is_palindrome = mod.is_palindrome

def test_palindrome():
    assert is_palindrome(DoublyListNode.from_list([1, 2, 1])) is True
    assert is_palindrome(DoublyListNode.from_list([1, 2])) is False
