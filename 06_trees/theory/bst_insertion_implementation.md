# BST Insertion Implementation

Complete, interview-ready insertion implementations with edge-case handling.

## Full Module-Style Function

Matches patterns used in this course's tree challenges:

```python
from typing import Optional
from shared.tree import TreeNode


def bst_insert(root: Optional[TreeNode], val: int) -> TreeNode:
    """Insert val into BST rooted at root. Return (possibly new) root."""
    if root is None:
        return TreeNode(val)

    current = root
    while True:
        if val < current.val:
            if current.left is None:
                current.left = TreeNode(val)
                return root
            current = current.left
        elif val > current.val:
            if current.right is None:
                current.right = TreeNode(val)
                return root
            current = current.right
        else:
            # Duplicate: no-op (or handle per problem spec)
            return root
```

## Recursive with Duplicate Policy

```python
def bst_insert_recursive(root: Optional[TreeNode], val: int) -> TreeNode:
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = bst_insert_recursive(root.left, val)
    elif val > root.val:
        root.right = bst_insert_recursive(root.right, val)
    return root
```

## Insert Multiple Values

```python
def bst_from_values(values: list[int]) -> Optional[TreeNode]:
    root: Optional[TreeNode] = None
    for v in values:
        root = bst_insert(root, v)
    return root


# Demo
root = bst_from_values([8, 3, 10, 1, 6, 14, 4, 7, 13])
```

## Verify Insert with In-Order

```python
def inorder(root: Optional[TreeNode]) -> list[int]:
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


assert inorder(root) == sorted([8, 3, 10, 1, 6, 14, 4, 7, 13])
```

## Insert with Parent Pointers (Advanced)

Some problems track parent for upward walks:

```python
class ParentTreeNode(TreeNode):
    def __init__(self, val: int = 0, parent: Optional["ParentTreeNode"] = None) -> None:
        super().__init__(val)
        self.parent = parent


def insert_with_parent(root: Optional[ParentTreeNode], val: int) -> ParentTreeNode:
    if root is None:
        return ParentTreeNode(val)

    node = root
    while True:
        if val < node.val:
            if node.left is None:
                node.left = ParentTreeNode(val, parent=node)
                break
            node = node.left
        else:
            if node.right is None:
                node.right = ParentTreeNode(val, parent=node)
                break
            node = node.right
    return root
```

## Class Wrapper

```python
class BST:
    def __init__(self) -> None:
        self.root: Optional[TreeNode] = None

    def insert(self, val: int) -> None:
        self.root = bst_insert(self.root, val)

    def contains(self, val: int) -> bool:
        node = self.root
        while node:
            if val == node.val:
                return True
            node = node.left if val < node.val else node.right
        return False
```

## Edge Cases Checklist

| Case | Expected |
|------|----------|
| Insert into empty tree | New node is root |
| Insert duplicate | Policy: ignore or allow in right |
| Insert min/max value | Walks to extreme leaf |
| Negative values | BST property still applies |

## Complexity

- **Time:** O(h) per insert
- **Space:** O(1) iterative, O(h) recursive call stack

For interview coding, prefer **iterative insert** — no stack overflow on skewed trees.
