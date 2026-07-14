# Queue Implementation

The interview-standard queue uses a **deque** or a **circular buffer**. Avoid list-based queues that pop from index 0.

## Deque-Based Queue (Python Idiom)

```python
from collections import deque


class Queue:
    def __init__(self) -> None:
        self._data: deque[int] = deque()

    def enqueue(self, value: int) -> None:
        self._data.append(value)

    def dequeue(self) -> int:
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.popleft()

    def front(self) -> int:
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self._data[0]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def size(self) -> int:
        return len(self._data)


q = Queue()
q.enqueue(1)
q.enqueue(2)
print(q.front())    # 1
print(q.dequeue())  # 1
```

## Circular Queue (Fixed Capacity)

Useful when memory is bounded. Track `front`, `rear`, and `count`.

```python
class CircularQueue:
    def __init__(self, capacity: int) -> None:
        self._data = [None] * capacity
        self._capacity = capacity
        self._front = 0
        self._size = 0

    def enqueue(self, value: int) -> bool:
        if self.is_full():
            return False
        rear = (self._front + self._size) % self._capacity
        self._data[rear] = value
        self._size += 1
        return True

    def dequeue(self) -> int:
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self._data[self._front]
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return value

    def front(self) -> int:
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self._data[self._front]

    def is_empty(self) -> bool:
        return self._size == 0

    def is_full(self) -> bool:
        return self._size == self._capacity
```

**Interview pitfall:** distinguish empty (`size == 0`) from full (`size == capacity`) when front == rear.

## Queue Using Two Stacks

Amortized O(1) enqueue and dequeue by transferring elements lazily.

```python
class QueueUsingStacks:
    def __init__(self) -> None:
        self._in_stack: list[int] = []
        self._out_stack: list[int] = []

    def enqueue(self, value: int) -> None:
        self._in_stack.append(value)

    def _transfer(self) -> None:
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())

    def dequeue(self) -> int:
        self._transfer()
        if not self._out_stack:
            raise IndexError("dequeue from empty queue")
        return self._out_stack.pop()

    def front(self) -> int:
        self._transfer()
        return self._out_stack[-1]
```

**Analysis:** each element is pushed twice and popped twice across its lifetime → **amortized O(1)**.

## BFS with a Queue — Graph Pattern

```python
from collections import deque
from typing import Hashable


def bfs_levels(adj: dict[Hashable, list[Hashable]], start: Hashable) -> list[list[Hashable]]:
    """Return nodes grouped by distance from start."""
    visited = {start}
    queue: deque[tuple[Hashable, int]] = deque([(start, 0)])
    levels: list[list[Hashable]] = []

    while queue:
        node, depth = queue.popleft()
        while len(levels) <= depth:
            levels.append([])
        levels[depth].append(node)

        for neighbor in adj.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))

    return levels
```

## Priority Queue with `heapq`

Not FIFO — elements leave by priority.

```python
import heapq

pq: list[tuple[int, str]] = []
heapq.heappush(pq, (3, "low"))
heapq.heappush(pq, (1, "high"))
heapq.heappush(pq, (2, "medium"))

print(heapq.heappop(pq))  # (1, 'high')
```

## Complexity Summary

| Implementation | enqueue | dequeue | Space |
|----------------|---------|---------|-------|
| `deque` | O(1) | O(1) | O(n) |
| Circular array | O(1) | O(1) | O(capacity) |
| Two stacks | O(1) amortized | O(1) amortized | O(n) |
| `heapq` priority queue | O(log n) | O(log n) | O(n) |
