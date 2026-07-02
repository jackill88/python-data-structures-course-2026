import importlib.util
import sys
from pathlib import Path

import pytest

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "remove_even_integers.py"
)
spec = importlib.util.spec_from_file_location("remove_even_integers", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["remove_even_integers"] = mod
spec.loader.exec_module(mod)

remove_even_integers = mod.remove_even_integers

@pytest.mark.parametrize("inp,expected", [
    ([1, 2, 3, 4, 5], [1, 3, 5]),
    ([2, 4, 6], []),
    ([], []),
    ([1, 3, 5], [1, 3, 5]),
])
def test_remove_even(inp, expected):
    assert remove_even_integers(inp) == expected
