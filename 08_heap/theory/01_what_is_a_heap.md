# What Is a Heap?

A **heap** is a complete binary tree that satisfies the **heap property**:

- **Max-heap:** every parent ≥ its children → maximum at the root
- **Min-heap:** every parent ≤ its children → minimum at the root

Heaps are the standard implementation of a **priority queue**: always extract the highest (or lowest) priority element efficiently.

## Why Heaps Matter in Interviews

| Pattern | Heap role |
|---------|-----------|
| Top K / Kth largest | Keep a size-k heap; root is the answer |
| Merge K sorted lists | Min-heap of list heads |
| Median from stream | Max-heap (lower half) + min-heap (upper half) |
| Dijkstra's shortest path | Min-heap on tentative distances |
| Task scheduling | Extract min/max priority next |

## Array Representation

A complete binary tree maps cleanly to a 0-indexed array — no pointers needed:

```
        9
       / \
      4   8
     / \ / \
    3  1 6  2

Array: [9, 4, 8, 3, 1, 6, 2]
```

| Node at index `i` | Relationship |
|-------------------|--------------|
| Parent | `(i - 1) // 2` |
| Left child | `2 * i + 1` |
| Right child | `2 * i + 2` |

```python
def parent(i: int) -> int:
    return (i - 1) // 2

def left_child(i: int) -> int:
    return 2 * i + 1

def right_child(i: int) -> int:
    return 2 * i + 2


arr = [9, 4, 8, 3, 1, 6, 2]
i = 1  # value 4
print(arr[parent(i)])       # 9
print(arr[left_child(i)])   # 3
print(arr[right_child(i)])  # 1
```

## Core Operations

| Operation | Description | Time |
|-----------|-------------|------|
| `peek` | View root (min/max) | O(1) |
| `push` / `insert` | Add element, sift up | O(log n) |
| `pop` / `extract` | Remove root, sift down | O(log n) |
| `heapify` / `build-heap` | Make array satisfy heap property | O(n) |

## Python's `heapq` — Min-Heap Only

```python
import heapq

nums = [3, 1, 4, 1, 5]
heapq.heapify(nums)          # O(n) — min-heap in place
print(heapq.heappop(nums))   # 1 — smallest
heapq.heappush(nums, 2)      # push 2, sift up
print(nums[0])               # peek → 1
```

> **Note:** Python's `heapq` is a **min-heap**. For max-heap behavior, negate values or use a wrapper.

## Heap vs Sorted List vs BST

| Structure | Get min/max | Insert | Remove min/max |
|-----------|-------------|--------|----------------|
| Unsorted array | O(n) | O(1) | O(n) |
| Sorted array | O(1) | O(n) | O(1) at end |
| BST | O(log n) | O(log n) | O(log n) |
| Heap | O(1) | O(log n) | O(log n) |

Heaps win when you need **repeated** access to the extreme value without full sorting.

## Complete Binary Tree Property

Heaps are always **complete** — levels are filled left to right. This guarantees the array representation has no gaps and `build-heap` runs in O(n).

## Interview Tips

1. **Default to `heapq`** in Python unless asked to implement from scratch.
2. **Top-K pattern** — use a size-k heap, not sorting the entire array O(n log n).
3. **Max-heap in Python** — push `-x`, pop and negate.
4. **Tuple heaps** — `heapq` compares first element, then second: `(priority, item)`.

## Key Takeaway

A heap is a complete binary tree with ordered parent-child relationships, stored in an array. It provides O(1) peek and O(log n) insert/extract — the backbone of priority queues and top-K problems.
