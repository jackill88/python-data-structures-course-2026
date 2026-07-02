import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "two_pairs_equal_sum.py"
)
spec = importlib.util.spec_from_file_location("two_pairs_equal_sum", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["two_pairs_equal_sum"] = mod
spec.loader.exec_module(mod)

find_two_pairs = mod.find_two_pairs


def test_two_pairs():
    result = find_two_pairs([3, 4, 7, 1, 2, 9, 8])
    assert result is not None
