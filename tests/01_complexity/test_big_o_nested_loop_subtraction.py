import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "01_complexity"
    / "challenges"
    / "big_o_nested_loop_subtraction.py"
)
spec = importlib.util.spec_from_file_location("big_o_nested_loop_subtraction", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["big_o_nested_loop_subtraction"] = mod
spec.loader.exec_module(mod)

time_complexity = mod.time_complexity


def test_nested_loop_subtraction():
    assert time_complexity() == "O(n^2)"
