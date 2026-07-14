# Implementing BST in Python

A BST class wraps the root pointer and exposes search, insert, delete, and traversal methods.

## Basic Class Skeleton

```python
from typing import Iterator, Optional
from shared.tree import TreeNode


class BST:
    def __init__(self) -> None:
        self.root: Optional[TreeNode] = None

    def search(self, val: int) -> bool:
        node = self.root
        while node:
            if val == node.val:
                return True
            node = node.left if val < node.val else node.right
        return False

    def insert(self, val: int) -> None:
        if self.root is None:
            self.root = TreeNode(val)
            return
        node = self.root
        while True:
            if val < node.val:
                if node.left is None:
                    node.left = TreeNode(val)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = TreeNode(val)
                    return
                node = node.right

    def inorder(self) -> list[int]:
        result: list[int] = []

        def dfs(node: Optional[TreeNode]) -> None:
            if node is None:
                return
            dfs(node.left)
            result.append(node.val)
            dfs(node.right)

        dfs(self.root)
        return result
```

## Recursive Insert

```python
def insert_recursive(root: Optional[TreeNode], val: int) -> TreeNode:
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_recursive(root.left, val)
    else:
        root.right = insert_recursive(root.right, val)
    return root
```

Return the (possibly new) subtree root — important when inserting at empty tree.

## Iterator Protocol (In-Order)

```python
class BSTIterator:
    def __init__(self, root: Optional[TreeNode]) -> None:
        self._stack: list[TreeNode] = []
        self._push_left(root)

    def _push_left(self, node: Optional[TreeNode]) -> None:
        while node:
            self._stack.append(node)
            node = node.left

    def __iter__(self) -> Iterator[int]:
        return self

    def __next__(self) -> int:
        if not self._stack:
            raise StopIteration
        node = self._stack.pop()
        self._push_left(node.right)
        return node.val
```

**Space:** O(h) for stack. Useful for "BST iterator" interview problems.

## Using `shared.tree.TreeNode`

Module challenges import `TreeNode` directly — you implement **functions** on trees, not always a full class:

```python
from typing import Optional
from shared.tree import TreeNode


def find_minimum(root: Optional[TreeNode]) -> Optional[int]:
    if root is None:
        return None
    while root.left:
        root = root.left
    return root.val
```

## Design Choices

| Decision | Options |
|----------|---------|
| Duplicates | Right subtree / count in node / reject |
| Empty tree | `None` root vs sentinel node |
| Return type | `bool` for search vs `TreeNode` reference |
| Balance | Plain BST vs AVL/RB wrapper |

## Testing Your BST

```python
def test_bst_inorder_sorted() -> None:
    tree = BST()
    for v in [8, 3, 10, 1, 6]:
        tree.insert(v)
    assert tree.inorder() == [1, 3, 6, 8, 10]
    assert tree.search(6) is True
    assert tree.search(99) is False
```

## Complexity Summary

| Method | Time | Space |
|--------|------|-------|
| search | O(h) | O(1) iterative |
| insert | O(h) | O(1) iterative |
| inorder | O(n) | O(h) recursion |

**h** = height. Balanced: h = O(log n). Skewed: h = O(n).
