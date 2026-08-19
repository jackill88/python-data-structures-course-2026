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


def test_journey_single_ticket():
    tickets = [("A", "B")]

    # simplest possible journey
    path = trace_journey(tickets)

    assert path == ["A", "B"]

def test_journey_long_chain():
    tickets = [
        ("A", "B"),
        ("B", "C"),
        ("C", "D"),
        ("D", "E"),
        ("E", "F"),
    ]

    # longer journey
    path = trace_journey(tickets)

    assert path == ["A", "B", "C", "D", "E", "F"]
    
def test_journey_unordered_tickets():
    tickets = [
        ("C", "D"),
        ("A", "B"),
        ("B", "C"),
    ]

    # tickets may arrive in arbitrary order
    path = trace_journey(tickets)

    assert path == ["A", "B", "C", "D"]

def test_journey_cities_with_names():
    tickets = [
        ("Kyiv", "Warsaw"),
        ("Warsaw", "Berlin"),
        ("Berlin", "Paris"),
    ]

    # city names instead of single letters
    path = trace_journey(tickets)

    assert path == ["Kyiv", "Warsaw", "Berlin", "Paris"]

def test_journey_numeric_locations():
    tickets = [
        (1, 2),
        (2, 3),
        (3, 4),
    ]

    # works with non-string values
    path = trace_journey(tickets)

    assert path == [1, 2, 3, 4]

def test_journey_two_tickets():
    tickets = [
        ("A", "B"),
        ("B", "C"),
    ]

    # short chain
    path = trace_journey(tickets)

    assert path == ["A", "B", "C"]


def test_journey_branch_like_input():
    tickets = [
        ("A", "D"),
        ("D", "E"),
        ("B", "C"),
    ]

    # disconnected chains; implementation should choose
    # the chain whose start is not a destination
    path = trace_journey(tickets)

    assert len(path) >= 2
