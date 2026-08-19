import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "two_pairs_equal_sum.py"
)
spec = importlib.util.spec_from_file_location("two_pairs_equal_sum", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["two_pairs_equal_sum"] = mod
spec.loader.exec_module(mod)

find_two_pairs = mod.find_two_pairs


def test_two_pairs_standard():
    """Standard case where matching pairs exist (3+7 = 1+9 = 10)."""
    result = find_two_pairs([3, 4, 7, 1, 2, 9, 8])
    assert result is not None
    # Validate the result structure and sums if returned as ((a, b), (c, d))
    (a, b), (c, d) = result
    assert a + b == c + d


def test_two_pairs_with_negative_numbers():
    """Handles arrays containing negative numbers and zero (-3 + 5 = 2, -1 + 3 = 2)."""
    result = find_two_pairs([-3, -1, 0, 3, 5])
    assert result is not None
    (a, b), (c, d) = result
    assert a + b == c + d


# --- Boundary & Edge Cases (Should return None) ---

def test_no_matching_pairs():
    """Powers of two have unique pair sums; no two pairs share a sum."""
    result = find_two_pairs([1, 2, 4, 8, 16])
    assert result is None


def test_insufficient_elements():
    """Fewer than 4 elements cannot form two pairs."""
    assert find_two_pairs([]) is None
    assert find_two_pairs([1]) is None
    assert find_two_pairs([1, 2]) is None
    assert find_two_pairs([1, 2, 3]) is None


def test_strictly_increasing_no_pairs():
    """Small array with distinct pair sums."""
    assert find_two_pairs([1, 10, 100, 1000]) is None