import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "07_trie"
    / "challenges"
    / "word_formation_trie.py"
)
spec = importlib.util.spec_from_file_location("word_formation_trie", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["word_formation_trie"] = mod
spec.loader.exec_module(mod)

can_form_words = mod.can_form_words


def test_word_form():
    result = can_form_words("ate", ["eat", "tea", "ate", "bat"])
    assert set(result) == {"eat", "tea", "ate"}
