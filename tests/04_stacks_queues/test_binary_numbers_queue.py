import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "binary_numbers_queue.py"
)
spec = importlib.util.spec_from_file_location("binary_numbers_queue", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["binary_numbers_queue"] = mod
spec.loader.exec_module(mod)

generate_binary_numbers = mod.generate_binary_numbers

def test_binary():
    assert generate_binary_numbers(5) == ["1", "10", "11", "100", "101"]
