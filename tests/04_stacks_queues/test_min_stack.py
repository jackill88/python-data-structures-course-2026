import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "min_stack.py"
)
spec = importlib.util.spec_from_file_location("min_stack", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["min_stack"] = mod
spec.loader.exec_module(mod)

MinStack = mod.MinStack

def test_min_stack():
    s = MinStack()
    s.push(2)
    s.push(0)
    s.push(3)
    s.push(0)
    assert s.get_min() == 0
    s.pop()
    assert s.get_min() == 0
    s.pop()
    assert s.get_min() == 0
    s.pop()
    assert s.get_min() == 2
