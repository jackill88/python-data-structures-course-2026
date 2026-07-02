import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "08_heap"
    / "challenges"
    / "k_smallest.py"
)
spec = importlib.util.spec_from_file_location("k_smallest", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["k_smallest"] = mod
spec.loader.exec_module(mod)

k_smallest = mod.k_smallest


def test_k_smallest():
    assert k_smallest([3, 1, 4, 1, 5], 3) == [1, 1, 3]
