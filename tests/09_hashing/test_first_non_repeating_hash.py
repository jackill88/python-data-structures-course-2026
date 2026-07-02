import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "first_non_repeating_hash.py"
)
spec = importlib.util.spec_from_file_location("first_non_repeating_hash", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["first_non_repeating_hash"] = mod
spec.loader.exec_module(mod)

first_non_repeating_hash = mod.first_non_repeating_hash


def test_fnr_hash():
    assert first_non_repeating_hash([2, 3, 2, 4, 3, 5]) == 4
