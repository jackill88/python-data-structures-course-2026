import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "08_heap"
    / "challenges"
    / "max_heap_to_min_heap.py"
)
spec = importlib.util.spec_from_file_location("max_heap_to_min_heap", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["max_heap_to_min_heap"] = mod
spec.loader.exec_module(mod)

convert_max_to_min_heap = mod.convert_max_to_min_heap


def test_convert_heap():
    arr = [9, 4, 8, 3, 1, 6, 2]
    result = convert_max_to_min_heap(arr)
    # min-heap property
    for i, v in enumerate(result):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < len(result):
            assert result[left] >= v
        if right < len(result):
            assert result[right] >= v
