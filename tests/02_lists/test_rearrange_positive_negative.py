import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "rearrange_positive_negative.py"
)
spec = importlib.util.spec_from_file_location("rearrange_positive_negative", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["rearrange_positive_negative"] = mod
spec.loader.exec_module(mod)

rearrange_positive_negative = mod.rearrange_positive_negative

def test_rearrange_pn():
    result = rearrange_positive_negative([3, -1, 2, -4, 5])
    negatives = [x for x in result if x < 0]
    positives = [x for x in result if x >= 0]
    assert result.index(negatives[0]) < result.index(positives[0])
    assert sorted(negatives) == sorted([x for x in [3, -1, 2, -4, 5] if x < 0])
    assert sorted(positives) == sorted([x for x in [3, -1, 2, -4, 5] if x >= 0])
