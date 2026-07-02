import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "word_formation_hash.py"
)
spec = importlib.util.spec_from_file_location("word_formation_hash", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["word_formation_hash"] = mod
spec.loader.exec_module(mod)

words_from_chars = mod.words_from_chars


def test_word_hash():
    result = words_from_chars("ate", ["eat", "tea", "ate", "bat"])
    assert set(result) == {"eat", "tea", "ate"}
