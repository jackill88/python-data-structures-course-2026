# Trees vs Hash Table

Both trees and hash tables store and retrieve data, but they optimize for different operations. Choosing the right one is a common interview decision point.

## Quick Comparison

| Feature | Hash Table | Binary Search Tree (balanced) |
|---------|------------|-------------------------------|
| Average search | O(1) | O(log n) |
| Worst search | O(n) | O(log n) |
| Ordered traversal | No | Yes (in-order) |
| Range queries | No | Yes — O(log n + k) |
| Min / max key | O(n) scan | O(log n) or O(1) with augmentation |
| Memory | Moderate + overhead | Pointer overhead per node |
| Key requirement | Hashable | Comparable (`<`, `>`) |

## When to Use a Hash Table

```python
# O(1) average — "have I seen this before?"
def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```

**Choose hashing when:**

- You need fast **exact lookup** by key
- Order does not matter
- You count frequencies or track complements
- Input size is large and O(1) matters

## When to Use a Tree

```python
# BST — find kth smallest (in-order / augmented tree)
class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right


def kth_smallest(root: TreeNode | None, k: int) -> int:
    stack: list[TreeNode] = []
    node = root
    while True:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
```

**Choose a tree when:**

- You need **sorted order** or **in-order traversal**
- Range queries: all keys between `a` and `b`
- Finding predecessor / successor
- Data is already tree-shaped (file systems, org charts)

## Side-by-Side: Two Sum Variants

### Unsorted array — hash table wins

```python
def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    index_of: dict[int, int] = {}
    for i, x in enumerate(nums):
        if target - x in index_of:
            return index_of[target - x], i
        index_of[x] = i
    return None
```

### Sorted array — two pointers (no hash needed)

```python
def two_sum_sorted(nums: list[int], target: int) -> tuple[int, int] | None:
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return left, right
        if s < target:
            left += 1
        else:
            right -= 1
    return None
```

## Hybrid Patterns

| Pattern | Structure |
|---------|-----------|
| LRU Cache | Hash map + doubly linked list |
| Trie (prefix tree) | Tree specialized for strings — not a general hash table |
| Heap + Hash | O(1) lookup with O(log n) priority extraction |

## Decision Flowchart

```
Need exact lookup by key?
  ├─ Yes → Need sorted order or range queries?
  │         ├─ Yes → Tree (BST, balanced BST, or sorted structure)
  │         └─ No  → Hash table
  └─ No → Consider array, stack, queue, graph, etc.
```

## Interview Sound Bites

- "I'll use a hash map for O(1) average lookups."
- "If we need the kth smallest or a range sum on sorted keys, a BST or sorted array is better."
- "Hash tables trade ordering for speed; trees trade a log factor for structure."

## Key Takeaway

Hash tables excel at **unordered, fast lookup**. Trees excel at **ordered data and range operations**. Pick based on whether ordering matters, not habit.
