import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "symmetric_pairs.py"
)
spec = importlib.util.spec_from_file_location("symmetric_pairs", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["symmetric_pairs"] = mod
spec.loader.exec_module(mod)

find_symmetric_pairs = mod.find_symmetric_pairs


def test_symmetric():
    pairs = [(1, 2), (2, 1), (3, 4), (4, 3)]
    result = find_symmetric_pairs(pairs)
    assert (1, 2) in result or (2, 1) in result
