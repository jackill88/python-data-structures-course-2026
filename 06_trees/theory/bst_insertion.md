# BST Insertion

Inserting into a BST means finding the correct **leaf position** where the BST property holds, then attaching a new node.

## Algorithm

1. If tree is empty, new node becomes root.
2. Compare value with current node:
   - **Less** → go left; if no left child, attach here
   - **Greater or equal** → go right; if no right child, attach here
3. Repeat until placed.

## Walkthrough

Insert **6** into:

```
        8
       / \
      3   10
     / \
    1   6  ← already exists? or insert 5:
```

Insert **5**: 5 < 8 → left to 3; 5 > 3 → right; attach as right child of 3... but 6 exists. 5 < 6 → left of 6.

```
        8
       / \
      3   10
     / \
    1   6
       /
      5
```

## Iterative Insert — O(h) Time, O(1) Extra Space

```python
from typing import Optional
from shared.tree import TreeNode


def insert(root: Optional[TreeNode], val: int) -> TreeNode:
    if root is None:
        return TreeNode(val)

    node = root
    while True:
        if val < node.val:
            if node.left is None:
                node.left = TreeNode(val)
                break
            node = node.left
        else:
            if node.right is None:
                node.right = TreeNode(val)
                break
            node = node.right
    return root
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

## Duplicate Handling

| Policy | Behavior |
|--------|----------|
| Allow duplicates in right | `val >= node.val` goes right |
| Reject duplicates | Return early if `val == node.val` |
| Store count | Increment `node.count` instead of new node |

## Insertion Order Affects Shape

```python
# Sorted input → right-skewed (worst case)
for v in [1, 2, 3, 4, 5]:
    root = insert(root, v)

# Random order → expected O(log n) height
```

## Bulk Insert from List

```python
def build_bst(values: list[int]) -> Optional[TreeNode]:
    root: Optional[TreeNode] = None
    for v in values:
        root = insert(root, v)
    return root
```

For sorted input, prefer **balanced construction** (sorted array → middle as root).

## After Insert — Self-Balancing (Preview)

In AVL/RB trees, insertion is followed by **rotations** or **recoloring** to restore balance. Plain BST insertion stops at leaf attach.

## Common Mistakes

1. **Forgetting to return root** in recursive insert when tree was empty.
2. **Using `<` on both sides** — duplicates need a consistent rule.
3. **Not updating parent pointer** when using explicit parent links (less common in Python interviews).

## Complexity

| Case | Time | Space |
|------|------|-------|
| Balanced | O(log n) | O(1) iterative / O(log n) recursive |
| Skewed | O(n) | O(n) recursive stack |
