# Max Heap — Introduction & Implementation

In a **max-heap**, every parent is greater than or equal to its children. The largest element always sits at index `0`.

## Heap Property (Max)

For every node at index `i` (except root):

```
arr[parent(i)] >= arr[i]
```

## Sift Up (Insert)

Add the new element at the end of the array, then swap with parent while parent is smaller:

```python
def sift_up(arr: list[int], i: int) -> None:
    while i > 0:
        p = (i - 1) // 2
        if arr[p] >= arr[i]:
            break
        arr[p], arr[i] = arr[i], arr[p]
        i = p


def push_max(arr: list[int], value: int) -> None:
    arr.append(value)
    sift_up(arr, len(arr) - 1)
```

## Sift Down (Extract Max)

Swap root with last element, remove last, then restore heap property downward:

```python
def sift_down(arr: list[int], i: int, size: int) -> None:
    while True:
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < size and arr[left] > arr[largest]:
            largest = left
        if right < size and arr[right] > arr[largest]:
            largest = right
        if largest == i:
            break

        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest


def pop_max(arr: list[int]) -> int:
    if not arr:
        raise IndexError("pop from empty heap")
    top = arr[0]
    arr[0] = arr[-1]
    arr.pop()
    if arr:
        sift_down(arr, 0, len(arr))
    return top
```

## Build Max-Heap — O(n)

Apply `sift_down` to every non-leaf node from bottom to top:

```python
def build_max_heap(arr: list[int]) -> None:
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(arr, i, n)
```

Why O(n)? Most nodes are near leaves and sift only a short distance. Mathematical analysis: Σ of heights yields linear total work.

## Full MaxHeap Class

```python
class MaxHeap:
    def __init__(self, data: list[int] | None = None) -> None:
        self._data = list(data or [])
        build_max_heap(self._data)

    def push(self, value: int) -> None:
        push_max(self._data, value)

    def pop(self) -> int:
        return pop_max(self._data)

    def peek(self) -> int:
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def __len__(self) -> int:
        return len(self._data)


# Demo
h = MaxHeap([3, 1, 4, 1, 5, 9, 2])
print(h.pop())  # 9
print(h.pop())  # 5
print(h.peek()) # 4
```

## Max-Heap with Python's `heapq`

`heapq` is min-heap only. Negate values for max-heap semantics:

```python
import heapq

nums = [3, 1, 4, 1, 5]
max_heap = [-x for x in nums]
heapq.heapify(max_heap)

largest = -heapq.heappop(max_heap)  # 5
heapq.heappush(max_heap, -9)
print(-max_heap[0])  # peek → 9
```

## K Largest Elements Pattern

Keep a **min-heap of size k** while scanning — root is the k-th largest seen so far:

```python
import heapq
from typing import List


def k_largest(nums: List[int], k: int) -> List[int]:
    heap: list[int] = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)  # evict smallest in the top-k window
    return sorted(heap, reverse=True)


print(k_largest([3, 1, 4, 1, 5, 9, 2, 6], 3))  # [9, 6, 5]
```

> **Insight:** A size-k **min-heap** solves "k largest" because the root is the weakest survivor in the elite group.

## Complexity Summary

| Operation | Time |
|-----------|------|
| `peek` | O(1) |
| `push` | O(log n) |
| `pop` | O(log n) |
| `build-heap` | O(n) |

## Key Takeaway

Max-heaps keep the largest element at the root. Master **sift up** (insert), **sift down** (extract), and **build-heap** — or use `heapq` with negation in Python.
