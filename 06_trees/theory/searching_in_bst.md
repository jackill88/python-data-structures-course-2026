# Searching in BST

BST search exploits ordering: at each node, eliminate **half the remaining tree** (if balanced).

## Standard Iterative Search

```python
from typing import Optional
from shared.tree import TreeNode


def search_bst(root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
    node = root
    while node:
        if target == node.val:
            return node
        node = node.left if target < node.val else node.right
    return None


def search_bst_bool(root: Optional[TreeNode], target: int) -> bool:
    return search_bst(root, target) is not None
```

**Time:** O(h). **Space:** O(1).

## Recursive Search

```python
def search_recursive(root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
    if root is None or root.val == target:
        return root
    if target < root.val:
        return search_recursive(root.left, target)
    return search_recursive(root.right, target)
```

## Search for Closest Value

```python
def closest_value(root: Optional[TreeNode], target: float) -> int:
    node = root
    closest = root.val if root else 0
    while node:
        if abs(node.val - target) < abs(closest - target):
            closest = node.val
        node = node.left if target < node.val else node.right
    return closest
```

## Floor and Ceiling

**Floor** — largest value ≤ target. **Ceiling** — smallest value ≥ target.

```python
def floor(root: Optional[TreeNode], target: int) -> Optional[int]:
    result: Optional[int] = None
    node = root
    while node:
        if node.val == target:
            return node.val
        if node.val < target:
            result = node.val
            node = node.right
        else:
            node = node.left
    return result


def ceiling(root: Optional[TreeNode], target: int) -> Optional[int]:
    result: Optional[int] = None
    node = root
    while node:
        if node.val == target:
            return node.val
        if node.val > target:
            result = node.val
            node = node.left
        else:
            node = node.right
    return result
```

## Range Search

Find all values in [low, high]:

```python
def range_search(root: Optional[TreeNode], low: int, high: int) -> list[int]:
    result: list[int] = []

    def dfs(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        if low <= node.val <= high:
            dfs(node.left)
            result.append(node.val)
            dfs(node.right)
        elif node.val < low:
            dfs(node.right)
        else:
            dfs(node.left)

    dfs(root)
    return result
```

Prune subtrees that cannot contain values in range.

## Kth Smallest — Order-Statistic Search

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

In-order position k gives kth smallest.

## Kth Maximum

```python
def kth_largest(root: Optional[TreeNode], k: int) -> int:
    stack: list[TreeNode] = []
    node = root
    while True:
        while node:
            stack.append(node)
            node = node.right
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.left
```

## Ancestors of a Target

```python
def ancestors(root: Optional[TreeNode], target: int) -> list[int]:
    path: list[int] = []
    node = root
    while node:
        path.append(node.val)
        if target == node.val:
            return path[:-1]
        node = node.left if target < node.val else node.right
    return []
```

## Complexity Summary

| Operation | Time | Space |
|-----------|------|-------|
| Standard search | O(h) | O(1) |
| Range search | O(k + h) | O(h) |
| Kth smallest | O(h + k) | O(h) |

**h** = height. Balanced BST: h = O(log n).

## Interview Tips

1. Return **node** vs **bool** vs **value** — read the spec.
2. For "search in rotated BST" or "search 2D matrix" — different problem families.
3. Always mention **O(h)** and note when skew makes it O(n).
