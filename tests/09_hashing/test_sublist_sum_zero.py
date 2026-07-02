import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "sublist_sum_zero.py"
)
spec = importlib.util.spec_from_file_location("sublist_sum_zero", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["sublist_sum_zero"] = mod
spec.loader.exec_module(mod)

sublist_sum_zero = mod.sublist_sum_zero


def test_sublist_zero():
    assert sublist_sum_zero([4, 2, -3, 1, 6]) == (1, 3)
