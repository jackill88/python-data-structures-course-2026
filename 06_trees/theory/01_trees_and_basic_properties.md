# Trees and Basic Properties

A **tree** is a connected, acyclic graph. In computer science we usually work with **rooted trees** where one node is designated the **root** and parent/child relationships flow downward.

## Formal Properties

For a tree with **n** nodes:

| Property | Value |
|----------|-------|
| Number of edges | **n − 1** |
| Cycles | None |
| Connectivity | Exactly one path between any two nodes |
| Leaves | Nodes with no children (degree 1 in rooted view, except root) |

## Terminology

- **Root** — top node; no parent
- **Parent / child** — direct edge upward/downward
- **Sibling** — nodes sharing the same parent
- **Leaf** — node with no children
- **Internal node** — non-leaf (not always including root — clarify in interviews)
- **Depth** — edges from root to node
- **Height** — longest root-to-leaf path (or max depth of any node)
- **Subtree** — node plus all descendants

## Binary Tree

Each node has **at most two** children: **left** and **right**.

```python
from shared.tree import TreeNode

#       1
#      / \
#     2   3
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
```

## Level-Order Construction

This course provides `TreeNode.from_level_order`:

```python
from shared.tree import TreeNode

root = TreeNode.from_level_order([1, 2, 3, 4, 5, None, 6])
#        1
#       / \
#      2   3
#     / \   \
#    4  5    6
```

`None` marks a missing child in level-order serialization.

## Tree vs Graph

```
Tree:  one path between nodes, n-1 edges, no cycles
Graph: may have cycles, multiple paths, arbitrary degree
```

## Common Tree Types (Preview)

| Type | Key trait |
|------|-----------|
| Binary tree | ≤ 2 children per node |
| BST | left < node < right |
| Complete binary tree | filled left-to-right by level |
| Full binary tree | every node has 0 or 2 children |
| Balanced (AVL, RB) | height bounded by O(log n) |
| B-tree family | multi-way nodes for disk storage |

## Counting Nodes — Recursive

```python
from typing import Optional
from shared.tree import TreeNode


def count_nodes(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)
```

**Time:** O(n). **Space:** O(h) recursion stack, h = height.

## Height of a Tree

```python
def height(root: Optional[TreeNode]) -> int:
    if root is None:
        return -1  # or 0 depending on convention
    return 1 + max(height(root.left), height(root.right))
```

Clarify convention: empty tree height −1 vs 0; single node height 0 vs 1.

## Interview Tips

1. Always confirm if the tree is **binary**, **BST**, or **n-ary**.
2. Ask about **balanced vs skewed** — affects complexity.
3. For serialization, agree on **null markers** (level-order with `None` is common).
4. **n nodes → n − 1 edges** is a fast tree sanity check.
