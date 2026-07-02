import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "rearrange_max_min.py"
)
spec = importlib.util.spec_from_file_location("rearrange_max_min", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["rearrange_max_min"] = mod
spec.loader.exec_module(mod)

rearrange_max_min = mod.rearrange_max_min

def test_rearrange_max_min():
    assert rearrange_max_min([1, 2, 3, 4, 5]) == [5, 1, 4, 2, 3]
    assert rearrange_max_min([1, 2]) == [2, 1]
