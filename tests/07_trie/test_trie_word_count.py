import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "07_trie"
    / "challenges"
    / "trie_word_count.py"
)
spec = importlib.util.spec_from_file_location("trie_word_count", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["trie_word_count"] = mod
spec.loader.exec_module(mod)

Trie = mod.Trie


def test_count():
    t = Trie()
    for w in ["cat", "car", "dog"]:
        t.insert(w)
    assert t.count_words() == 3
