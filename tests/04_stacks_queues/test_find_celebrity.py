import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "find_celebrity.py"
)
spec = importlib.util.spec_from_file_location("find_celebrity", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["find_celebrity"] = mod
spec.loader.exec_module(mod)

find_celebrity = mod.find_celebrity

def test_celebrity():
    # 0 knows 1, 2; 1 knows 2; 2 knows nobody -> 2 is celebrity
    knows = lambda i, j: (i, j) in {(0, 1), (0, 2), (1, 2)}
    assert find_celebrity(knows, 3) == 2
