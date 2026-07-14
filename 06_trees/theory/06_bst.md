# Binary Search Tree (BST)

A **Binary Search Tree** is a binary tree with the **BST property**:

> For every node `n`, all values in the **left subtree** are **less than** `n.val`, and all values in the **right subtree** are **greater than** `n.val`.

Typically **duplicates** are placed in the right subtree (or disallowed — clarify in interviews).

## Example

```
        8
       / \
      3   10
     / \    \
    1   6    14
       / \   /
      4   7 13
```

- Left of 8: {1, 3, 4, 6, 7} — all < 8
- Right of 8: {10, 13, 14} — all > 8

## Why BSTs Matter

| Operation | Average (balanced) | Worst (skewed) |
|-----------|-------------------|----------------|
| Search | O(log n) | O(n) |
| Insert | O(log n) | O(n) |
| Delete | O(log n) | O(n) |
| Min / Max | O(log n) | O(n) |
| In-order traversal | O(n) sorted output | O(n) |

## BST Property Check

```python
from typing import Optional
from shared.tree import TreeNode


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    def validate(node: Optional[TreeNode], lo: float, hi: float) -> bool:
        if node is None:
            return True
        if not (lo < node.val < hi):
            return False
        return validate(node.left, lo, node.val) and validate(
            node.right, node.val, hi
        )

    return validate(root, float("-inf"), float("inf"))
```

Pass **valid ranges** down — checking only immediate children is insufficient.

## In-Order = Sorted Order

```python
def inorder(root: Optional[TreeNode]) -> list[int]:
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)
```

For a valid BST, in-order output is **strictly increasing** (if no duplicates).

## Search in BST

```python
def search(root: Optional[TreeNode], target: int) -> bool:
    node = root
    while node:
        if target == node.val:
            return True
        node = node.left if target < node.val else node.right
    return False
```

## Find Minimum / Maximum

```python
def find_min(root: Optional[TreeNode]) -> Optional[int]:
    if root is None:
        return None
    while root.left:
        root = root.left
    return root.val


def find_max(root: Optional[TreeNode]) -> Optional[int]:
    if root is None:
        return None
    while root.right:
        root = root.right
    return root.val
```

## Kth Largest / Smallest

- **Kth smallest** — in-order, stop at k
- **Kth largest** — reverse in-order (right, node, left)

```python
def kth_smallest(root: Optional[TreeNode], k: int) -> int:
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

## BST vs Hash Table

| | BST | Hash |
|---|-----|------|
| Search average | O(log n) | O(1) |
| Ordered traversal | Yes (in-order) | No |
| Worst case | O(n) if skewed | O(n) rare |
| Range queries | Efficient | Hard |

## Interview Tips

1. **Validate BST** with min/max bounds, not just parent comparison.
2. **Successor/predecessor** — go right once then all the way left (successor).
3. Mention **self-balancing** when insert order is unknown or sorted.
