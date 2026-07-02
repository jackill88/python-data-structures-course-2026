import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "list_subset.py"
)
spec = importlib.util.spec_from_file_location("list_subset", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["list_subset"] = mod
spec.loader.exec_module(mod)

is_subset = mod.is_subset


def test_subset():
    assert is_subset([1, 2], [1, 2, 3]) is True
    assert is_subset([1, 2, 2], [1, 2]) is False
