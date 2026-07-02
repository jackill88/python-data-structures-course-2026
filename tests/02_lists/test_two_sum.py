import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "two_sum.py"
)
spec = importlib.util.spec_from_file_location("two_sum", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["two_sum"] = mod
spec.loader.exec_module(mod)

find_two_numbers = mod.find_two_numbers

def test_two_sum():
    assert find_two_numbers([2, 7, 11, 15], 9) == (0, 1)
    assert find_two_numbers([1, 2, 3], 10) is None
