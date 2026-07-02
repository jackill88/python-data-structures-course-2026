import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "lists_disjoint.py"
)
spec = importlib.util.spec_from_file_location("lists_disjoint", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["lists_disjoint"] = mod
spec.loader.exec_module(mod)

are_disjoint = mod.are_disjoint


def test_disjoint():
    assert are_disjoint([1, 2], [3, 4]) is True
    assert are_disjoint([1, 2], [2, 3]) is False
