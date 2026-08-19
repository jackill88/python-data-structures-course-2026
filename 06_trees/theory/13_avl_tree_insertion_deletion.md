# AVL Tree — Insertion and Deletion

An **AVL tree** is a self-balancing BST where the **balance factor** of every node is in **{-1, 0, 1}**.

**Balance factor** = height(left) − height(right).

## Why AVL?

Guarantees **O(log n)** height → O(log n) search, insert, delete. Stricter than Red-Black → more rotations on insert/delete, faster lookups.

## Rotations

Four cases fix imbalance with **O(1)** pointer rearrangements.

### Left-Left (Right rotation)

```
      z                y
     / \              / \
    y   T4    →      x   z
   / \              / \ / \
  x  T3            T1 T2 T3 T4
 / \
T1 T2
```

```python
from typing import Optional
from shared.tree import TreeNode


def rotate_right(y: TreeNode) -> TreeNode:
    x = y.left
    assert x is not None
    t2 = x.right
    x.right = y
    y.left = t2
    return x
```

### Right-Right (Left rotation)

```
  z                     y
 / \                   / \
T1  y       →         z   x
   / \               / \ / \
  T2  x             T1 T2 T3 T4
     / \
    T3 T4
```

```python
def rotate_left(x: TreeNode) -> TreeNode:
    y = x.right
    assert y is not None
    t2 = y.left
    y.left = x
    x.right = t2
    return y
```

### Left-Right / Right-Left

Double rotation: rotate child first, then parent.
```
LR: rotate_left(left child), then rotate_right(node)
RL: rotate_right(right child), then rotate_left(node)
```

Example: a node is left-heavy, but its left child is right-heavy.
```
        z
       / \
      y   T4
     / \
   T1   x
       / \
      T2 T3
```

Step 1: rotate_left(y)
Step 2: rotate_right(z)


#### A good mnemonic:
```
LL → rotate right
RR → rotate left
LR → rotate left, then right
RL → rotate right, then left
```

The first rotation is always applied to the child to straighten the zig-zag; the second rotation is applied to the parent to balance the tree.



## Height Helper

```python
def height(node: Optional[TreeNode]) -> int:
    if node is None:
        return -1
    return 1 + max(height(node.left), height(node.right))


def balance_factor(node: TreeNode) -> int:
    return height(node.left) - height(node.right)
```

Production AVL stores heights in nodes to avoid recomputation.

## Insertion Outline

1. Standard BST insert
2. Walk up ancestors updating heights
3. If |balance factor| > 1 at any node, rotate

### Rebalance After Insert

```python
def rebalance(node: TreeNode) -> TreeNode:
    bf = balance_factor(node)
    if bf > 1:
        if balance_factor(node.left) < 0:  # LR
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if bf < -1:
        if balance_factor(node.right) > 0:  # RL
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


def avl_insert_clean(node: Optional[TreeNode], val: int) -> TreeNode:
    if node is None:
        return TreeNode(val)
    if val < node.val:
        node.left = avl_insert_clean(node.left, val)
    elif val > node.val:
        node.right = avl_insert_clean(node.right, val)
    return rebalance(node)
```

## Deletion Outline

1. Standard BST delete
2. Rebalance every ancestor on the path up

Deletion may require **O(log n) rotations** in the worst case.

```python
def avl_delete(node: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    if node is None:
        return None
    if val < node.val:
        node.left = avl_delete(node.left, val)
    elif val > node.val:
        node.right = avl_delete(node.right, val)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        succ = node.right
        while succ.left:
            succ = succ.left
        node.val = succ.val
        node.right = avl_delete(node.right, succ.val)
    return rebalance(node) if node else None
```

## Case Summary

| Imbalance | Shape | Fix |
|-----------|-------|-----|
| LL | Left child's left subtree heavy | Right rotate |
| RR | Right child's right subtree heavy | Left rotate |
| LR | Left child's right subtree heavy | Left rotate child, right rotate node |
| RL | Right child's left subtree heavy | Right rotate child, left rotate node |

## Complexity

| Operation | Time |
|-----------|------|
| Search | O(log n) |
| Insert | O(log n) |
| Delete | O(log n) |
| Rotations per insert | ≤ 2 |

## Interview Expectations

- Explain **balance factor** and **four rotation cases**
- Draw LL and RR before coding
- Full production AVL with stored heights is long — pseudocode + rotations often sufficient
- Compare to Red-Black: AVL = faster lookup, more rotations on write
