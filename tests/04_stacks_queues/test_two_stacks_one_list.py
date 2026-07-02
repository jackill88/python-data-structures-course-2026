import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "two_stacks_one_list.py"
)
spec = importlib.util.spec_from_file_location("two_stacks_one_list", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["two_stacks_one_list"] = mod
spec.loader.exec_module(mod)

TwoStacks = mod.TwoStacks

def test_two_stacks():
    ts = TwoStacks(10)
    ts.push1(1)
    ts.push1(2)
    ts.push2(10)
    assert ts.pop1() == 2
    assert ts.pop2() == 10
