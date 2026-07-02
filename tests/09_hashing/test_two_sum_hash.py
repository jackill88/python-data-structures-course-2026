import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "two_sum_hash.py"
)
spec = importlib.util.spec_from_file_location("two_sum_hash", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["two_sum_hash"] = mod
spec.loader.exec_module(mod)

two_sum_hash = mod.two_sum_hash


def test_two_sum_hash():
    assert two_sum_hash([2, 7, 11, 15], 9) == (0, 1)
