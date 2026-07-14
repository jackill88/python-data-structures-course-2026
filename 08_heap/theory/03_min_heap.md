# Min Heap — Introduction & Implementation

In a **min-heap**, every parent is less than or equal to its children. The smallest element is always at index `0`.

## Heap Property (Min)

For every node at index `i` (except root):

```
arr[parent(i)] <= arr[i]
```

## Sift Up (Insert)

```python
def sift_up_min(arr: list[int], i: int) -> None:
    while i > 0:
        p = (i - 1) // 2
        if arr[p] <= arr[i]:
            break
        arr[p], arr[i] = arr[i], arr[p]
        i = p


def push_min(arr: list[int], value: int) -> None:
    arr.append(value)
    sift_up_min(arr, len(arr) - 1)
```

## Sift Down (Extract Min)

```python
def sift_down_min(arr: list[int], i: int, size: int) -> None:
    while True:
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < size and arr[left] < arr[smallest]:
            smallest = left
        if right < size and arr[right] < arr[smallest]:
            smallest = right
        if smallest == i:
            break

        arr[i], arr[smallest] = arr[smallest], arr[i]
        i = smallest


def pop_min(arr: list[int]) -> int:
    if not arr:
        raise IndexError("pop from empty heap")
    top = arr[0]
    arr[0] = arr[-1]
    arr.pop()
    if arr:
        sift_down_min(arr, 0, len(arr))
    return top
```

## Build Min-Heap — O(n)

```python
def build_min_heap(arr: list[int]) -> None:
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        sift_down_min(arr, i, n)


data = [9, 4, 8, 3, 1, 6, 2]
build_min_heap(data)
print(data[0])  # 1 — minimum at root
```

## Python `heapq` — Native Min-Heap

```python
import heapq

nums = [9, 4, 8, 3, 1, 6, 2]
heapq.heapify(nums)           # in-place min-heap

print(heapq.heappop(nums))    # 1
heapq.heappush(nums, 0)
print(nums[0])                # 0 — peek
```

## K Smallest Elements Pattern

Keep a **max-heap of size k** — root is the largest among the k smallest candidates (the cutoff):

```python
import heapq
from typing import List


def k_smallest(nums: List[int], k: int) -> List[int]:
    heap: list[int] = []  # we'll store negatives for max-heap via min-heap trick
    for x in nums:
        heapq.heappush(heap, -x)
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted(-x for x in heap)


print(k_smallest([9, 4, 8, 3, 1, 6, 2], 3))  # [1, 2, 3]
```

Alternative with explicit max-heap class from the max-heap lesson — both are O(n log k).

## Merge K Sorted Lists

Classic min-heap application — always expand the smallest current head:

```python
import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, nxt: "ListNode | None" = None):
        self.val = val
        self.next = nxt


def merge_k_sorted(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    heap: list[tuple[int, int, ListNode]] = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

    dummy = ListNode()
    tail = dummy

    while heap:
        val, i, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))

    return dummy.next
```

## Converting Max-Heap to Min-Heap

Given a valid max-heap array, **re-heapify** as min-heap in O(n):

```python
def max_to_min_heap(arr: list[int]) -> list[int]:
    # Any permutation of elements can be re-heapified
    build_min_heap(arr)
    return arr


max_heap = [9, 4, 8, 3, 1, 6, 2]
print(max_to_min_heap(max_heap))  # min-heap array, e.g. [1, 3, 2, 4, 9, 6, 8]
```

## Tuple Priority Queues

`heapq` compares tuples lexicographically:

```python
import heapq

tasks: list[tuple[int, str]] = []
heapq.heappush(tasks, (3, "low priority"))
heapq.heappush(tasks, (1, "urgent"))
heapq.heappush(tasks, (2, "medium"))

print(heapq.heappop(tasks))  # (1, 'urgent')
```

**Tie-breaker tip:** add a counter as second element to avoid comparing non-comparable payloads:

```python
counter = 0
heapq.heappush(tasks, (1, counter, payload))
counter += 1
```

## Complexity Summary

| Operation | Time |
|-----------|------|
| `peek` | O(1) |
| `push` | O(log n) |
| `pop` | O(log n) |
| `build-heap` | O(n) |

## Key Takeaway

Min-heaps expose the smallest element at the root. Python's `heapq` is a min-heap out of the box — use it for k-smallest, merge-k, and Dijkstra-style problems.
