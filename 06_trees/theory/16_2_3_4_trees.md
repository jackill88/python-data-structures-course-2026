# 2-3-4 Trees

A **2-3-4 tree** (order-4 B-tree) generalizes the 2-3 tree: each node holds **1 to 3 keys** and has **2 to 4 children**. All leaves remain at the same depth.

## Node Types

| Keys | Children | Name |
|------|----------|------|
| 1 | 2 | 2-node |
| 2 | 3 | 3-node |
| 3 | 4 | 4-node |

```
2-node:   [a]
         /   \

3-node:  [a | b]
        /  |  \

4-node:  [a | b | c]
        / | | \
```

## Why 2-3-4 Trees Matter

1. **Perfect balance** — all leaves same depth
2. **O(log n)** search/insert/delete
3. **Direct link to Red-Black trees** — 2-3-4 trees are isomorphic to RB trees (4-nodes ↔ two red children under black parent)

## Search

Same as 2-3 tree with one extra key comparison per node.

```python
def search(node, key) -> bool:
    if node is None:
        return False
    keys = node.keys
    if key in keys:
        return True
    i = 0
    while i < len(keys) and key > keys[i]:
        i += 1
    return search(node.children[i], key)
```

## Insertion

### Step 1: Search to leaf, insert key in sorted position

### Step 2: If node has 4 keys (overflow after insert into 4-node)

Split into two 2-nodes, promote **middle key** to parent.

```
Overflow: [10 | 20 | 30 | 40]  (after inserting into full node)

Split:
  Left [10 | 20]   promote 30   Right [40]
```

### Step 3: Propagate splits upward; new root if necessary

## Top-Down Insertion (Alternative)

Split full nodes **on the way down** so you never insert into a full leaf — simplifies implementation (used in some textbook algorithms).

```
If child is 4-node, split child before descending
```

## Deletion (Overview)

Mirror of 2-3 tree deletion:

1. **Delete from leaf** — borrow or merge if underflow
2. **Delete from internal node** — replace with predecessor/successor
3. **Merge** adjacent siblings through parent when borrow impossible

Underflow in a 2-node child is fixed by:
- **Borrow** key from sibling (with parent adjustment)
- **Merge** with sibling, pulling separator from parent

## Connection to Red-Black Trees

| 2-3-4 tree | Red-Black tree |
|------------|----------------|
| 4-node | Black parent with two red children |
| Split 4-node | Color flip + possible rotation |
| Same asymptotics | Same O(log n) guarantees |

Understanding 2-3-4 trees explains **why RB insert fix-up works** — splits and color flips preserve black-height.

## Connection to B-Trees

B-tree of order **m** allows up to **m−1** keys per node. 2-3-4 tree = **B-tree of order 4**.

Database indexes use high-order B-trees (hundreds of keys per node) to minimize disk reads.

## Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| Search | O(log n) | Base of log is up to 4 |
| Insert | O(log n) | Split propagates |
| Delete | O(log n) | Merge/borrow propagates |

Fewer levels than binary trees: height ≤ **log₂ n** (actually log base related to branching).

## Interview Talking Points

1. **2-3-4** = always balanced multi-way search tree
2. **Split on overflow**, **merge on underflow**
3. **Isomorphic to Red-Black** — mention if asked about RB tree intuition
4. **B-tree generalization** for disk-based storage

## When Not to Implement Fully

Full 2-3-4 code is long. In interviews, describe **search path**, **split middle promote**, and **merge through parent** — sufficient for senior-level tree theory questions.
