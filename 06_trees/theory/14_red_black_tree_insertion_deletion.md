# Red-Black Tree — Insertion and Deletion

A **Red-Black tree** is a self-balancing BST where each node is colored **red** or **black** and five properties hold:

1. Every node is red or black
2. The root is **black**
3. All leaves (NIL) are **black**
4. Red nodes have **black children** only (no two consecutive reds)
5. Every path from node to descendant leaf has the **same number of black nodes** (black-height)

These rules guarantee height ≤ **2 log(n + 1)** — O(log n) operations.

## Node with Color

```python
from enum import Enum
from typing import Optional


class Color(Enum):
    RED = 1
    BLACK = 2


class RBNode:
    def __init__(
        self,
        val: int,
        color: Color = Color.RED,
        left: Optional["RBNode"] = None,
        right: Optional["RBNode"] = None,
        parent: Optional["RBNode"] = None,
    ) -> None:
        self.val = val
        self.color = color
        self.left = left
        self.right = right
        self.parent = parent
```

New nodes are inserted as **RED** (except root becomes black).

## Rotations

Same as AVL — left and right rotations restructure without breaking BST order.

```python
def rotate_left(node: RBNode, root: RBNode) -> RBNode:
    right_child = node.right
    assert right_child is not None
    node.right = right_child.left
    if right_child.left:
        right_child.left.parent = node
    right_child.parent = node.parent
    if node.parent is None:
        root = right_child
    elif node is node.parent.left:
        node.parent.left = right_child
    else:
        node.parent.right = right_child
    right_child.left = node
    node.parent = right_child
    return root
```

## Insertion Fix-Up (Conceptual)

After BST insert as red:

| Case | Situation | Fix |
|------|-----------|-----|
| 1 | Parent is black | Done |
| 2 | Uncle is red | Recolor parent, uncle, grandparent; continue up |
| 3 | Uncle black, triangle | Rotate parent to line case |
| 4 | Uncle black, line | Rotate grandparent + recolor |

**Zig-zag** (triangle) becomes **zig-zig** (line) with one rotation, then fix as line case.

## Insert Fix — Interview-Level Pseudocode

```
insert(node as RED)
while parent is RED:
    if parent is left child of grandparent:
        if uncle is RED:
            recolor; move up to grandparent
        else:
            if node is right child: rotate left on parent
            rotate right on grandparent; recolor
    else: (mirror for right child)
root.color = BLACK
```

## Deletion — Harder Than Insert

Delete follows BST delete, then fix **double-black** violations:

- If deleted node was red → done
- If black → sibling-based cases (sibling red/black, nephew colors)

Deletion has **O(log n)** cases — interviewers rarely require full implementation; know it exists and is messier than insert.

## Red-Black vs AVL

| | Red-Black | AVL |
|---|-----------|-----|
| Balance | Relaxed | Strict (|BF| ≤ 1) |
| Lookup | O(log n), slightly slower constants | Faster |
| Insert/delete rotations | Fewer | More |
| Used in | Java TreeMap, Linux kernel rbtree | Databases where read-heavy |

## Python's `sortedcontainers` / `bisect`

Standard library has no RB tree, but `list` + `bisect` gives sorted order with O(n) insert. For true O(log n) ordered maps, use third-party structures or implement RB conceptually.

## Complexity

| Operation | Worst time |
|-----------|------------|
| Search | O(log n) |
| Insert | O(log n) |
| Delete | O(log n) |

## What to Say in Interviews

1. **Five properties** — especially no consecutive reds and black-height
2. **Insert** — recolor + ≤ 2 rotations
3. **Delete** — mention double-black fix without memorizing all sibling cases
4. **Why used** — practical balance with fewer rotations than AVL on updates

## Minimal Insert Example (Conceptual)

Insert 10, 20, 30 in order into empty RB tree:

- 30 insert causes red-red violation
- Left rotate on 10 fixes to balanced black-root structure with 20 on top

Draw color flips — interviewers value diagrams over 100 lines of fix-up code.
