import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "next_greater_element.py"
)
spec = importlib.util.spec_from_file_location("next_greater_element", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["next_greater_element"] = mod
spec.loader.exec_module(mod)

next_greater_element = mod.next_greater_element

def test_nge():
    assert next_greater_elements([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
