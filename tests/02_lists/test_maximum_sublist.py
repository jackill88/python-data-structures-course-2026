import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "maximum_sublist.py"
)
spec = importlib.util.spec_from_file_location("maximum_sublist", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["maximum_sublist"] = mod
spec.loader.exec_module(mod)

maximum_sublist = mod.maximum_sublist

def test_max_sublist():
    assert maximum_sublist([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert maximum_sublist([1]) == 1
    assert maximum_sublist([-1]) == -1
