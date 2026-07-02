# What Is a Queue?

A **queue** is a linear data structure that follows **First-In, First-Out (FIFO)** ordering. The element that has been waiting the longest is removed first.

Think of a line at a ticket counter: newcomers join the **rear**; service happens at the **front**.

## Core Operations

| Operation | Description | Typical Time |
|-----------|-------------|--------------|
| `enqueue(x)` | Add `x` to the rear | O(1) |
| `dequeue()` | Remove and return the front element | O(1) |
| `front()` / `peek()` | View the front without removing | O(1) |
| `is_empty()` | Check if the queue is empty | O(1) |
| `size()` | Return the number of elements | O(1) |

## Why Queues Matter in Interviews

Queues model **fair, ordered processing**:

- **BFS** — explore graph/tree level by level
- **Sliding window** — deque tracks window indices or values
- **Task scheduling** — jobs processed in arrival order
- **Buffering** — producer/consumer pipelines
- **Level-order tree traversal** — process nodes breadth-first

## Python's Built-in Queue

**Never use a list for dequeue from index 0** — `list.pop(0)` is O(n).

Use `collections.deque` instead:

```python
from collections import deque

queue: deque[int] = deque()

queue.append(10)      # enqueue at rear
queue.append(20)
queue.append(30)

print(queue[0])       # peek front → 10
print(queue.popleft())  # dequeue → 10
print(queue.popleft())  # dequeue → 20
print(len(queue))     # size → 1
```

## Queue Variants

| Variant | Behavior |
|---------|----------|
| **Simple queue** | FIFO at both ends fixed |
| **Circular queue** | fixed-size buffer, wrap-around indices |
| **Deque (double-ended queue)** | O(1) insert/remove at both ends |
| **Priority queue** | highest/lowest priority leaves first (`heapq` in Python) |

## Real-World Analogy

```
enqueue(1)  enqueue(2)  enqueue(3)

front → [1, 2, 3] ← rear

dequeue() removes 1
front → [2, 3]
```

## Interview Tips

1. **BFS template** — `deque` + visited set + level tracking when needed.
2. **Queue from two stacks** — lazy transfer amortizes to O(1) per operation.
3. **Circular queue** — watch front/rear pointers and "full vs empty" conditions.
4. **Priority queue** — use `heapq`; not a true FIFO structure.

## Common Complexity

- `deque` enqueue/dequeue: **O(1)**
- Space: **O(n)** for `n` elements
