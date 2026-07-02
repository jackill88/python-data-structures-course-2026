import importlib.util
import sys
from pathlib import Path

from collections import deque

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "04_stacks_queues"
    / "challenges"
    / "queue_using_stacks.py"
)
spec = importlib.util.spec_from_file_location("queue_using_stacks", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["queue_using_stacks"] = mod
spec.loader.exec_module(mod)

QueueUsingStacks = mod.QueueUsingStacks

def test_queue_stacks():
    q = QueueUsingStacks()
    q.enqueue(1)
    q.enqueue(2)
    assert q.peek() == 1
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.is_empty() is True
