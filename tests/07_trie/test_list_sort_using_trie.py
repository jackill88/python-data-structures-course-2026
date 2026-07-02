import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "07_trie"
    / "challenges"
    / "list_sort_using_trie.py"
)
spec = importlib.util.spec_from_file_location("list_sort_using_trie", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["list_sort_using_trie"] = mod
spec.loader.exec_module(mod)

sort_with_trie = mod.sort_with_trie


def test_sort_trie():
    assert sort_with_trie(["dog", "cat", "car"]) == ["car", "cat", "dog"]
