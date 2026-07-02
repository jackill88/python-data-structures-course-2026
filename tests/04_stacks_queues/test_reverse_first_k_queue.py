import importlib.util
import sys
from pathlib import Path

from collections import deque

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "reverse_first_k_queue.py"
)
spec = importlib.util.spec_from_file_location("reverse_first_k_queue", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["reverse_first_k_queue"] = mod
spec.loader.exec_module(mod)

reverse_first_k = mod.reverse_first_k

def test_reverse_k():
    q = deque([1, 2, 3, 4, 5])
    result = reverse_first_k(q, 3)
    assert list(result) == [3, 2, 1, 4, 5]
