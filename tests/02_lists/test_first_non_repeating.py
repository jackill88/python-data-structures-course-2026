import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "first_non_repeating.py"
)
spec = importlib.util.spec_from_file_location("first_non_repeating", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["first_non_repeating"] = mod
spec.loader.exec_module(mod)

first_non_repeating = mod.first_non_repeating

def test_first_non_repeating():
    assert first_non_repeating([2, 3, 2, 4, 3, 5]) == 4
    assert first_non_repeating([1, 1, 2, 2]) is None
