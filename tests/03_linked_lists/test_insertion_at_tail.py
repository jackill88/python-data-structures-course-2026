import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "03_linked_lists"
    / "challenges"
    / "insertion_at_tail.py"
)
spec = importlib.util.spec_from_file_location("insertion_at_tail", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["insertion_at_tail"] = mod
spec.loader.exec_module(mod)

insert_at_tail = mod.insert_at_tail

def test_insert_tail():
    head = insert_at_tail(None, 1)
    assert head.to_list() == [1]
    head = insert_at_tail(head, 2)
    assert head.to_list() == [1, 2]
