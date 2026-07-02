# Complete Binary Trees

A **complete binary tree** fills every level except possibly the last, and the last level is filled **from left to right** with no gaps.

## Visual Examples

```
Complete:                 Not complete:
       1                        1
      / \                      / \
     2   3                    2   3
    / \  /                    /     \
   4  5 6                    4       6
                             (gap at 5's position)
```

## Properties

For a complete binary tree with **n** nodes:

| Property | Value |
|----------|-------|
| Height | ⌊log₂ n⌋ |
| Leaves | ⌈n/2⌉ in last level or distributed |
| Array indexing | Children of `i`: `2i+1`, `2i+2`; parent: `(i-1)//2` |

## Array Representation

Complete trees map cleanly to a **0-indexed array** — the basis of **binary heaps**.

```python
# Tree:     1
#          / \
#         2   3
#        / \
#       4   5

heap = [1, 2, 3, 4, 5]

def left_child(i: int) -> int:
    return 2 * i + 1

def right_child(i: int) -> int:
    return 2 * i + 2

def parent(i: int) -> int:
    return (i - 1) // 2
```

## Relationship to Other Types

```
Perfect ⊂ Complete ⊂ Binary tree

Perfect:   all levels fully filled
Complete:  last level left-packed
Full:      0 or 2 children per node (independent property)
```

A tree can be **complete** without being **full** (node with one child in last level).

## Heaps Are Complete Binary Trees

| Heap type | Property |
|-----------|----------|
| Min-heap | Parent ≤ children |
| Max-heap | Parent ≥ children |

Insert: add at next open slot (end of array), **bubble up**.  
Extract-min/max: swap root with last, shrink, **bubble down**.

```python
def heap_push(heap: list[int], value: int) -> None:
    heap.append(value)
    i = len(heap) - 1
    while i > 0:
        p = (i - 1) // 2
        if heap[i] < heap[p]:
            heap[i], heap[p] = heap[p], heap[i]
            i = p
        else:
            break
```

## Counting Nodes in Last Level

For complete tree with height h (root at 0):

- Levels 0..h−1 have **2^h − 1** nodes total
- Last level has **n − (2^h − 1)** nodes, all left-packed

## Interview Use Cases

1. **Heap problems** — kth largest, merge k sorted lists, median stream
2. **Verify completeness** — BFS until you see a `None` gap
3. **Index math** — O(1) navigation without pointers

## Checking Completeness (BFS)

```python
from collections import deque
from typing import Optional
from shared.tree import TreeNode


def is_complete(root: Optional[TreeNode]) -> bool:
    if root is None:
        return True
    queue: deque[Optional[TreeNode]] = deque([root])
    saw_gap = False

    while queue:
        node = queue.popleft()
        if node is None:
            saw_gap = True
        else:
            if saw_gap:
                return False
            queue.append(node.left)
            queue.append(node.right)
    return True
```

After the first missing child, all subsequent nodes must be missing too.

## Complexity

- Navigation via indices: **O(1)**
- BFS completeness check: **O(n)**
