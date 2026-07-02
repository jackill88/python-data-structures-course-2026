import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "sort_stack.py"
)
spec = importlib.util.spec_from_file_location("sort_stack", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["sort_stack"] = mod
spec.loader.exec_module(mod)

sort_stack = mod.sort_stack

def test_sort_stack():
    assert sort_stack([3, 1, 4, 2]) == [1, 2, 3, 4]
