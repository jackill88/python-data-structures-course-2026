import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "rotate_list.py"
)
spec = importlib.util.spec_from_file_location("rotate_list", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["rotate_list"] = mod
spec.loader.exec_module(mod)

rotate_list = mod.rotate_list

def test_rotate():
    assert rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert rotate_list([1, 2], 3) == [2, 1]
