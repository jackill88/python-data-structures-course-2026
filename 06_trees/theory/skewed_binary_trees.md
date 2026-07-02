# Skewed Binary Trees

A **skewed** binary tree is one where every internal node has **at most one child**. It degenerates into essentially a **linked list**.

## Left-Skewed vs Right-Skewed

```
Left-skewed:          Right-skewed:

    4                     1
   /                       \
  3                         2
 /                           \
2                             3
/                               \
1                                 4
```

## How Skewed Trees Arise

1. **Sorted insertion into a plain BST** — always append to the same side
2. **Bad luck** without balancing
3. **Intentional** adversarial test data

```python
# Inserting 1, 2, 3, 4, 5 in order into a plain BST
# produces a right-skewed tree
```

## Complexity Impact

| Operation | Balanced tree | Skewed tree |
|-----------|---------------|-------------|
| Search | O(log n) | **O(n)** |
| Insert | O(log n) | **O(n)** |
| Delete | O(log n) | **O(n)** |
| Height | O(log n) | **O(n)** |
| DFS stack depth | O(log n) | **O(n)** |

A skewed BST provides **no advantage** over a sorted linked list for search.

## Detecting Skewness

```python
from typing import Optional
from shared.tree import TreeNode


def is_skewed(root: Optional[TreeNode]) -> bool:
    node = root
    while node:
        if node.left and node.right:
            return False
        node = node.left if node.left else node.right
    return True
```

## Fixing Skew — Self-Balancing Trees

| Approach | Mechanism |
|----------|-----------|
| AVL tree | Rotations when balance factor exceeds ±1 |
| Red-Black tree | Color rules + rotations |
| Randomized treap | Heap priority randomization |
| Bulk build | Sort + construct balanced BST in O(n) |

## Construct Balanced BST from Sorted Array

```python
from typing import List, Optional
from shared.tree import TreeNode


def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    def build(lo: int, hi: int) -> Optional[TreeNode]:
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        node = TreeNode(nums[mid])
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(nums) - 1)
```

**Time:** O(n). Produces height **O(log n)**.

## Interview Warning Signs

- Input arrives **sorted** or **reverse sorted**
- Recursive DFS on deep skewed tree → **stack overflow** risk (use iterative)
- Stated complexity assumes **balanced** — mention degradation if skew is possible

## Skewed vs Complete vs Perfect

| Shape | Structure |
|-------|-----------|
| Skewed | Max height, one child chain |
| Complete | Left-packed levels, heap-friendly |
| Perfect | Full + all leaves same depth |

Skewed is the **worst case** for binary search trees; interviews often test whether you know how to prevent it.
