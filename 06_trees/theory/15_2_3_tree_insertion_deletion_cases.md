# 2-3 Tree — Insertion and Deletion Cases

A **2-3 tree** is a **balanced search tree** where every internal node has **2 or 3 children** and holds **1 or 2 keys** respectively. All leaves are at the **same depth**.

## Node Structure

| Keys in node | Children | Type |
|--------------|----------|------|
| 1 key | 2 children | 2-node |
| 2 keys | 3 children | 3-node |

```
2-node:  [ k ]          3-node:  [ k1 | k2 ]
         /   \                    /  |  \
```

## Properties

- Perfectly balanced: all leaves same level
- Height: **O(log n)** with base ~2 (more branching than binary)
- No rotations like AVL — **split and promote** instead

## Search

Compare key with node keys, follow appropriate child pointer — like BST but with 2 or 3-way branching.

```python
def search_23(node, key):
    if node is None:
        return False
    keys = node.keys  # 1 or 2 keys
    if key in keys:
        return True
    if len(keys) == 1:
        return search_23(node.left if key < keys[0] else node.right, key)
    # two keys: three children
    if key < keys[0]:
        return search_23(node.left, key)
    if key < keys[1]:
        return search_23(node.middle, key)
    return search_23(node.right, key)
```

## Insertion — Leaf Insert First

Always insert into a **leaf**, then fix upward.

### Case 1: Leaf has room (2-node leaf → 3-node leaf)

Insert key into leaf without overflow.

```
Before: [5]  + insert 3  →  After: [3 | 5]
```

### Case 2: Leaf overflow (3-node leaf + new key)

Split leaf into two 2-nodes, **promote middle key** to parent.

```
Leaf overflow: [3 | 5] + 4

Split:  [3]  [5]   promote 4 to parent
```

If parent overflows, split propagates upward.

### Case 3: Root split

When root overflows, create new root with promoted key — tree grows in height by 1.

```
Root was [7 | 9], insert causes split
New root: [8] with two children subtrees
```

## Insertion Algorithm Summary

```
1. Traverse to correct leaf
2. Insert key in sorted order in leaf
3. If leaf has ≤ 2 keys, done
4. Else split leaf:
   - Left gets smaller key
   - Right gets larger key
   - Promote middle to parent
5. If parent overflows, repeat split up
6. If root overflows, new root with promoted key
```

## Deletion Cases

Deletion is more involved — merge and borrow from siblings.

### Case A: Key in leaf

Simply remove if leaf doesn't underflow (2-node leaf becomes 1-key — actually 2-3 leaves always have 1-2 keys; underflow means empty internal restructuring).

In standard presentation:
- Delete from leaf
- If leaf underflows (0 keys in 2-node representation), **borrow** from sibling or **merge** with sibling

### Case B: Key in internal node

Replace with **predecessor** (max of left subtree) or **successor** (min of right subtree), then delete from leaf.

### Case C: Borrow from sibling

If sibling has extra key, rotate key through parent.

```
Parent [10]    → borrow →  Parent [7]
  /    \                      /    \
[5|6]  [12]               [5]    [7|12]
```

### Case D: Merge with sibling

Combine with sibling and parent separator key when neither sibling can lend.

```
Parent [10]     → merge →   [5 | 10 | 15]
  /    \                      |
 [5]   [15]                  (one node)
```

If merge causes parent underflow, propagate upward.

## 2-3 Tree vs 2-3-4 Tree

| | 2-3 tree | 2-3-4 tree |
|---|----------|------------|
| Max keys per node | 2 | 3 |
| Max children | 3 | 4 |
| Relationship | Equivalent branching ideas | Generalization |

## Complexity

| Operation | Time |
|-----------|------|
| Search | O(log n) |
| Insert | O(log n) |
| Delete | O(log n) |

## Interview Value

- Explains **B-tree family** intuition used in databases/file systems
- **Split/merge** mindset transfers to B-trees and LSM-trees
- Rarely require full 2-3 delete code — know **cases by name**

## Python Sketch — 2-Node / 3-Node Classes

```python
class TwoThreeNode:
    def __init__(self, keys: list[int], children: list):
        assert len(keys) in (1, 2)
        assert len(children) == len(keys) + 1
        self.keys = keys
        self.children = children
```

Full implementation is lengthy — focus on **split on insert** and **merge/borrow on delete** narratives.
