import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "09_hashing"
    / "challenges"
    / "trace_journey.py"
)
spec = importlib.util.spec_from_file_location("trace_journey", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["trace_journey"] = mod
spec.loader.exec_module(mod)

trace_journey = mod.trace_journey


def test_journey():
    tickets = [("A", "B"), ("B", "C"), ("A", "D"), ("D", "E"), ("C", "F")]
    # simplified: chain A->B->C->F
    path = trace_journey([("A", "B"), ("B", "C"), ("C", "D")])
    assert path == ["A", "B", "C", "D"]
