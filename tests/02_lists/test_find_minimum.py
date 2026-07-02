import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "find_minimum.py"
)
spec = importlib.util.spec_from_file_location("find_minimum", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["find_minimum"] = mod
spec.loader.exec_module(mod)

find_minimum = mod.find_minimum

def test_min():
    assert find_minimum([3, 1, 4, 1, 5]) == 1
    assert find_minimum([7]) == 7
