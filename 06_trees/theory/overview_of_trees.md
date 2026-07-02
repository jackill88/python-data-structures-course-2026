# Overview of Trees

Trees are among the most important structures in coding interviews. This lesson ties together concepts from the module and maps them to problem-solving strategies.

## The Tree Landscape

```
                        Tree (connected, acyclic)
                              |
            +-----------------+-----------------+
            |                                   |
      General tree                         Binary tree
      (n children)                              |
                    +------------+--------------+--------------+
                    |            |              |              |
               Binary search   Complete      Skewed        Balanced
                  tree         (heap)      (worst BST)    (AVL, RB)
                    |                                            |
              Search/insert/delete                          2-3, 2-3-4, B-tree
```

## Complexity Cheat Sheet

| Structure | Search | Insert | Delete | Notes |
|-----------|--------|--------|--------|-------|
| Binary tree | O(n) | O(n) | O(n) | No ordering |
| BST (balanced) | O(log n) | O(log n) | O(log n) | In-order sorted |
| BST (skewed) | O(n) | O(n) | O(n) | Like linked list |
| AVL / RB | O(log n) | O(log n) | O(log n) | Self-balancing |
| 2-3 / 2-3-4 / B-tree | O(log n) | O(log n) | O(log n) | Multi-way |
| Heap (complete) | O(n) find | O(log n) | O(log n) | Min/max in O(1) |

## Core Techniques

### 1. DFS — Top-Down (Pre-Order Thinking)
Pass information **down**: remaining path sum, current depth, valid BST range.

```python
def has_path_sum(root, target: int) -> bool:
    if root is None:
        return False
    if root.left is None and root.right is None:
        return root.val == target
    remaining = target - root.val
    return has_path_sum(root.left, remaining) or has_path_sum(root.right, remaining)
```

### 2. DFS — Bottom-Up (Post-Order Thinking)
Aggregate from children: height, diameter, max path sum, subtree size.

```python
def diameter(root) -> int:
    best = 0
    def height(node):
        nonlocal best
        if node is None:
            return 0
        lh = height(node.left)
        rh = height(node.right)
        best = max(best, lh + rh)
        return 1 + max(lh, rh)
    height(root)
    return best
```

### 3. BFS — Level-Order
Shortest path in unweighted tree, level grouping, completeness check.

### 4. BST Properties
- In-order → sorted
- Search by comparison
- Range queries with pruning

## Problem Pattern Map

| Pattern | Signal | Approach |
|---------|--------|----------|
| Path sum / path count | Root-to-leaf | DFS, pass remaining sum |
| LCA | Lowest common ancestor | DFS post-order or BST walk |
| Validate BST | Ordering | Min/max bounds |
| Kth smallest | Order statistic | In-order, stop at k |
| Serialize/deserialize | Tree ↔ string | BFS or pre-order with nulls |
| Diameter / max path | Any path | Post-order, combine child heights |
| Symmetric / mirror | Structure | Recursive compare |
| Nodes at distance k | Fixed hops | DFS with depth or BFS |

## This Module's Challenges

| Challenge | Core skill |
|-----------|------------|
| BST Minimum | Left-spine walk |
| BST Kth Maximum | Reverse in-order |
| BST Height | Post-order / recursion |
| BST Ancestors | Search path recording |
| Nodes at Distance K | DFS with depth tracking |

## Choosing the Right Tree

| Need | Structure |
|------|-----------|
| Sorted dynamic set, interviews | BST (know balancing exists) |
| Priority queue | Heap (complete binary tree) |
| Ordered map in production | Red-Black or B-tree |
| File system / database index | B-tree family |
| Pure hierarchy (org chart) | General n-ary tree |

## Common Pitfalls

1. **Empty tree** — always handle `root is None`
2. **Single node** — leaf vs root conventions
3. **Integer overflow** — path sum problems (less common in Python)
4. **Global state** — reset between test cases if using nonlocal
5. **Skewed tree** — mention O(n) vs O(log n)

## Study Order Recommendation

1. Binary tree traversals (recursive + iterative)
2. BST search, insert, delete
3. Validate BST, kth element, ancestors
4. Balance concepts (AVL/RB at high level)
5. Multi-way trees (2-3-4) for design discussions
6. Module challenges + quiz

## Key Formulas

- Tree with **n** nodes has **n − 1** edges
- Complete tree height: **⌊log₂ n⌋**
- Max nodes at height **h**: **2^(h+1) − 1** (perfect binary tree)
- BST in-order visit count for kth element: **O(h + k)**

Trees reward **clear recursive structure**. If you can identify what to pass down, what to return up, and what to track globally, most tree problems become systematic rather than magical.
