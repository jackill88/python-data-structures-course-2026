import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = Path(__file__).resolve().parents[2] / "01_complexity" / "challenges" / "nested_loop_multiplication_intermediate.py"
spec = importlib.util.spec_from_file_location("nested_loop_multiplication_intermediate", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["nested_loop_multiplication_intermediate"] = mod
spec.loader.exec_module(mod)

def test_intermediate():
    assert mod.time_complexity() == "O(n^2)"
