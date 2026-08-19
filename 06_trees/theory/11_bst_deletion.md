# BST Deletion

Deleting from a BST has **three cases** depending on the target node's children.

## The Three Cases

| Case | Node has | Action |
|------|----------|--------|
| 1 | No children (leaf) | Remove node |
| 2 | One child | Replace node with its child |
| 3 | Two children | Replace with **in-order successor** (or predecessor), then delete successor |

## In-Order Successor

Smallest value in the **right subtree** — go right once, then all the way left.

```python
from typing import Optional
from shared.tree import TreeNode


def min_node(node: TreeNode) -> TreeNode:
    while node.left:
        node = node.left
    return node
```

## Full Delete Implementation

```python
def delete_node(root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
    if root is None:
        return None

    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        # Found target
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left

        # Two children: successor replaces target
        successor = min_node(root.right)
        root.val = successor.val
        root.right = delete_node(root.right, successor.val)

    return root
```

## Walkthrough — Delete Two-Child Node

Delete **3** from:

```
        8
       / \
      3   10
     / \    \
    1   6    14
       / \   /
      4   7 13
```

1. Successor of 3 = **4** (min of right subtree)
2. Copy 4 into node 3
3. Delete 4 from right subtree (case 1 — leaf)

Result:

```
        8
       / \
      4   10
     / \    \
    1   6    14
       / \   /
          7 13
```

## Using Predecessor Instead

Predecessor = max of left subtree (left once, then all right). Either works — be consistent.

```python
def max_node(node: TreeNode) -> TreeNode:
    while node.right:
        node = node.right
    return node
```

## Iterative Delete (more complex)

Track `parent` pointer while searching; handle three cases at target. Recursive version is cleaner for interviews.

```python
from typing import Optional


class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


def delete_node(root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
    parent = None
    current = root

    # Find node to delete and its parent
    while current and current.val != key:
        parent = current
        if key < current.val:
            current = current.left
        else:
            current = current.right

    if current is None:
        return root  # key not found

    # Helper: replace parent's child pointer
    def replace_child(
        parent: Optional[TreeNode],
        old_child: TreeNode,
        new_child: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        nonlocal root

        if parent is None:
            root = new_child          # deleting the root
        elif parent.left is old_child:
            parent.left = new_child
        else:
            parent.right = new_child

        return root

    # Case 1: no left child
    if current.left is None:
        return replace_child(parent, current, current.right)

    # Case 2: no right child
    if current.right is None:
        return replace_child(parent, current, current.left)

    # Case 3: two children
    successor_parent = current
    successor = current.right

    while successor.left:
        successor_parent = successor
        successor = successor.left

    # Copy successor value
    current.val = successor.val

    # Remove successor node
    if successor_parent.left is successor:
        successor_parent.left = successor.right
    else:
        # successor was current.right
        successor_parent.right = successor.right

    return root
```

## Delete Minimum / Maximum

```python
def delete_min(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root is None:
        return None
    if root.left is None:
        return root.right
    root.left = delete_min(root.left)
    return root
```

## Complexity

| Case | Time |
|------|------|
| All cases | O(h) |
| Two-child | O(h) — find successor + delete |

**h** = height. Space O(h) for recursion.

## Common Mistakes

1. **Returning wrong subtree** when target not found — must return `root` unchanged.
2. **Deleting successor incorrectly** — delete by **value** after copy, not by pointer alias errors.
3. **Forgetting case 2** — one-child replacement must bypass deleted node.

## Interview Variants

- **Delete all occurrences** of a key (if duplicates allowed)
- **Soft delete** — mark node deleted, rebuild later
- **Range delete** — repeated single deletes or rebuild

## Relation to Module Challenges

BST delete is foundational for understanding **BST height**, **ancestors**, and **kth maximum** problems — even when challenges focus on search and traversal.
