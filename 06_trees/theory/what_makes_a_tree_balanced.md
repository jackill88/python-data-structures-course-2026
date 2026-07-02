# What Makes a Tree Balanced?

A balanced tree keeps **height small** relative to the number of nodes so search, insert, and delete stay efficient — typically **O(log n)** instead of **O(n)**.

There is no single universal definition; interviews use context-specific criteria.

## Height-Based Intuition

For **n** nodes:

| Shape | Height | Search time |
|-------|--------|-------------|
| Balanced | O(log n) | O(log n) |
| Skewed (linked-list shape) | O(n) | O(n) |

```
Balanced:          Skewed:
      4                1
     / \                \
    2   6                2
   / \ / \                \
  1  3 5  7                3
                              \
                               4
```

## Common Balance Definitions

### 1. AVL Balance
For every node, **|height(left) − height(right)| ≤ 1**.

Strictest common BST balance — guarantees O(log n) height.

### 2. Red-Black Balance
Relaxed rules via coloring ensure height ≤ **2 log(n + 1)** — still O(log n).

Used in `std::map` (C++) and many language runtimes.

### 3. Perfectly Balanced
All leaves at the same depth; all levels fully filled. Rare after insertions except complete trees of size 2^k − 1.

### 4. Complete Binary Tree
All levels filled except possibly the last, filled **left to right**. Heaps are complete binary trees.

### 5. Loose / Alpha Balance
Some texts say "balanced" if height = O(log n) without naming AVL/RB rules.

## Checking Balance — Interview Classic

```python
from typing import Optional
from shared.tree import TreeNode


def is_balanced(root: Optional[TreeNode]) -> bool:
    def check(node: Optional[TreeNode]) -> tuple[bool, int]:
        if node is None:
            return True, -1
        left_ok, left_h = check(node.left)
        right_ok, right_h = check(node.right)
        balanced = left_ok and right_ok and abs(left_h - right_h) <= 1
        return balanced, 1 + max(left_h, right_h)

    return check(root)[0]
```

**Time:** O(n) — each node visited once.  
Avoid recomputing height at every node (that becomes O(n²)).

## Why Balance Matters

| Operation | Balanced BST | Skewed BST |
|-----------|--------------|------------|
| Search | O(log n) | O(n) |
| Insert | O(log n) | O(n) |
| Delete | O(log n) | O(n) |
| Min / max | O(log n) or O(1)* | O(n) or O(1)* |

\*Min/max is O(1) only if you track pointers; standard BST walk is O(h).

## When Interviewers Say "Balanced"

- **"Check if balanced"** → usually AVL-style height difference ≤ 1 at every node.
- **"Design a balanced BST"** → AVL or Red-Black (know rotations conceptually).
- **"Heap"** → complete binary tree property, not AVL.

## Self-Balancing Strategies

1. **Rotations** — local tree surgery (AVL, RB)
2. **Splitting/merging nodes** — B-trees, 2-3 trees
3. **Randomized insertion** — treaps (expected balance)
4. **Rebuild periodically** — less common in interviews

## Key Takeaway

Balance is about **bounding height to O(log n)** so tree operations avoid degrading to linked-list performance.
