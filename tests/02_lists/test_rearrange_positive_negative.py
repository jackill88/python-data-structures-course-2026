import importlib.util
import sys
from pathlib import Path

import pytest

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "rearrange_positive_negative.py"
)
spec = importlib.util.spec_from_file_location("rearrange_positive_negative", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["rearrange_positive_negative"] = mod
spec.loader.exec_module(mod)

rearrange_positive_negative = mod.rearrange_positive_negative


def assert_partitioned(input_lst, result):
    """Negatives first, then zeros and positives; same multiset of values."""
    assert sorted(result) == sorted(input_lst)

    negative_indices = [i for i, x in enumerate(result) if x < 0]
    non_negative_indices = [i for i, x in enumerate(result) if x >= 0]

    if negative_indices and non_negative_indices:
        assert max(negative_indices) < min(non_negative_indices)


@pytest.mark.parametrize(
    "input_lst",
    [
        [3, -1, 2, -4, 5],
        [-3, -1, 2, 4],
        [-5, -1, -3],
        [1, 2, 3],
        [0, 1, 2],
        [0, 0, 0],
        [0, -1, 2, -2, 0],
        [-1],
        [5],
        [0],
        [],
        [1, -1, 1, -1],
        [-2, 0, -3, 0, 4],
    ],
)
def test_rearrange_positive_negative(input_lst):
    result = rearrange_positive_negative(input_lst)
    assert_partitioned(input_lst, result)
