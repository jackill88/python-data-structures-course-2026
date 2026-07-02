import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "valid_parentheses.py"
)
spec = importlib.util.spec_from_file_location("valid_parentheses", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["valid_parentheses"] = mod
spec.loader.exec_module(mod)

is_valid_parentheses = mod.is_valid_parentheses

def test_valid_parens():
    assert is_valid_parentheses("()[]{}") is True
    assert is_valid_parentheses("(]") is False
