import importlib.util
import sys
from pathlib import Path

import pytest

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "find_celebrity.py"
)
spec = importlib.util.spec_from_file_location("find_celebrity", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["find_celebrity"] = mod
spec.loader.exec_module(mod)

find_celebrity = mod.find_celebrity


@pytest.mark.parametrize(
    "knows_pairs,n,expected",
    [
        # 0 knows 1, 2; 1 knows 2; 2 knows nobody
        ({(0, 1), (0, 2), (1, 2)}, 3, 2),
        # celebrity at index 0
        ({(1, 0), (2, 0)}, 3, 0),
        # celebrity at index 1
        ({(0, 1), (2, 1)}, 3, 1),
        # two people, celebrity at 1
        ({(0, 1)}, 2, 1),
        # two people, mutual knowledge -> no celebrity
        ({(0, 1), (1, 0)}, 2, -1),
        # single person is the celebrity
        (set(), 1, 0),
        # four people, celebrity at 2
        ({(0, 1), (0, 2), (1, 2), (3, 2)}, 4, 2),
        # no celebrity in a four-person cycle
        ({(0, 1), (1, 2), (2, 3), (3, 1)}, 4, -1),
        # candidate known by all but knows someone -> no celebrity
        ({(0, 1), (1, 0), (0, 2)}, 3, -1),
    ],
)
def test_find_celebrity(knows_pairs, n, expected):
    knows = lambda i, j: (i, j) in knows_pairs
    assert find_celebrity(knows, n) == expected
