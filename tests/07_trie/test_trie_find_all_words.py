import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "07_trie"
    / "challenges"
    / "trie_find_all_words.py"
)
spec = importlib.util.spec_from_file_location("trie_find_all_words", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["trie_find_all_words"] = mod
spec.loader.exec_module(mod)

Trie = mod.Trie


def test_all_words():
    t = Trie()
    words = ["cat", "car", "dog"]
    for w in words:
        t.insert(w)
    assert sorted(t.find_all_words()) == sorted(words)
