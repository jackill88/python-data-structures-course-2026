import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "evaluate_postfix.py"
)
spec = importlib.util.spec_from_file_location("evaluate_postfix", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["evaluate_postfix"] = mod
spec.loader.exec_module(mod)

evaluate_postfix = mod.evaluate_postfix

def test_postfix():
    assert evaluate_postfix("3 4 + 2 *") == 14
    assert evaluate_postfix("5 1 2 + 4 * + 3 -") == 14
