# Binary Tree

A **binary tree** is a tree where each node has **at most two** children, referred to as **left** and **right**.

## Node Structure

```python
class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
```

This matches `shared.tree.TreeNode` used in module challenges.

## Types by Structure

| Type | Definition |
|------|------------|
| **Full** | Every node has 0 or 2 children |
| **Complete** | All levels full except last; last level filled left-to-right |
| **Perfect** | All internal nodes have 2 children; all leaves same depth |
| **Skewed** | Every node has ≤ 1 child (degenerates to linked list) |
| **Balanced** | Heights of subtrees differ by at most 1 (AVL sense) |

## Traversals Overview

| Order | Visit position | Mnemonic |
|-------|----------------|----------|
| Pre-order | Node, left, right | Copy tree, prefix expression |
| In-order | Left, node, right | BST → sorted order |
| Post-order | Left, right, node | Delete tree, postfix expression |
| Level-order | By depth (BFS) | Queue-based |

```python
from typing import List, Optional
from shared.tree import TreeNode


def preorder(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)


def inorder(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


def postorder(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]
```

## Iterative Pre-order (Stack)

```python
def preorder_iterative(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    result: List[int] = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result
```

Push right before left so left is processed first.

## Level-Order (BFS)

```python
from collections import deque


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    result: List[List[int]] = []
    queue: deque[TreeNode] = deque([root])

    while queue:
        level_size = len(queue)
        level: List[int] = []
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
```

## Max Depth

```python
def max_depth(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

## Counting Leaves

```python
def count_leaves(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves(root.left) + count_leaves(root.right)
```

## Complexity

| Traversal | Time | Space |
|-----------|------|-------|
| Any DFS order | O(n) | O(h) stack |
| Level-order BFS | O(n) | O(w) queue width |

**h** = height, **w** = max width (up to n/2 in complete tree).

## Interview Patterns

- **Recursive DFS** — divide and conquer on subtrees
- **Return values from children** — height, balance, diameter, path sum
- **Global / nonlocal state** — track max across recursive calls
- **Two nodes** — LCA, path between nodes
