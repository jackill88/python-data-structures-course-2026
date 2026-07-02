import importlib.util
import sys
from pathlib import Path

import pytest

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "merge_two_sorted_lists.py"
)
spec = importlib.util.spec_from_file_location("merge_two_sorted_lists", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["merge_two_sorted_lists"] = mod
spec.loader.exec_module(mod)

merge_two_sorted_lists = mod.merge_two_sorted_lists

@pytest.mark.parametrize("a,b,expected", [
    ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6]),
    ([], [1, 2], [1, 2]),
    ([1], [], [1]),
    ([], [], []),
])
def test_merge(a, b, expected):
    assert merge_two_sorted_lists(a, b) == expected
