import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "08_heap"
    / "challenges"
    / "k_largest.py"
)
spec = importlib.util.spec_from_file_location("k_largest", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["k_largest"] = mod
spec.loader.exec_module(mod)

k_largest = mod.k_largest


def test_k_largest():
    assert k_largest([3, 1, 4, 1, 5], 3) == [5, 4, 3]
