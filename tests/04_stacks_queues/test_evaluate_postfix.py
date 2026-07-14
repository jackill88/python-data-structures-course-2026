import importlib.util
import sys
from pathlib import Path

import pytest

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


@pytest.mark.parametrize(
    "expression,expected",
    [
        ("3 4 + 2 *", 14),
        ("5 1 2 + 4 * + 3 -", 14),
        ("42", 42),
        ("10 3 -", 7),
        ("3 10 -", -7),
        ("6 7 *", 42),
        ("20 5 /", 4),
        ("5 20 /", 0),
        ("2 3 4 * +", 14),
        ("2 3 + 4 *", 20),
        ("1 2 + 3 + 4 +", 10),
    ],
)
def test_evaluate_postfix(expression, expected):
    assert evaluate_postfix(expression) == expected
