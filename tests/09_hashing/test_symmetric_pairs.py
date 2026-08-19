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

def test_symmetric_multiple_pairs():
    pairs = [(1, 2), (2, 1), (3, 4), (4, 3)]
    result = find_symmetric_pairs(pairs)

    assert len(result) == 2
    assert any(p in result for p in [(1, 2), (2, 1)])
    assert any(p in result for p in [(3, 4), (4, 3)])


def test_no_symmetric_pairs():
    pairs = [(1, 2), (3, 4), (5, 6)]

    assert find_symmetric_pairs(pairs) == []


def test_self_symmetric_pairs():
    pairs = [(1, 1), (2, 2)]

    result = find_symmetric_pairs(pairs)

    assert (1, 1) in result
    assert (2, 2) in result


def test_duplicate_pairs():
    pairs = [(1, 2), (2, 1), (1, 2), (2, 1)]

    result = find_symmetric_pairs(pairs)

    assert any(p in result for p in [(1, 2), (2, 1)])

