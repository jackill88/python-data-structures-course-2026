import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "second_maximum.py"
)
spec = importlib.util.spec_from_file_location("second_maximum", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["second_maximum"] = mod
spec.loader.exec_module(mod)

find_second_maximum = mod.find_second_maximum

def test_second_max():
    assert find_second_maximum([1, 5, 3, 5, 2]) == 3
    assert find_second_maximum([1, 1, 1]) is None
