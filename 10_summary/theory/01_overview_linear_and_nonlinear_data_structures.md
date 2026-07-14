# Overview of Linear & Non-Linear Data Structures

This course covered the core structures used in coding interviews. This lesson organizes them into **linear** (sequential) and **non-linear** (hierarchical or networked) families and maps each to the problems they solve best.

## Linear Data Structures

Elements are arranged in a **sequence**. Each element (except the first/last) has a unique predecessor and successor.

| Structure | Module | Access pattern | Key operations | Typical use |
|-----------|--------|----------------|----------------|-------------|
| **Array / List** | 02 Lists | Index O(1) | append, slice, scan | Two pointers, sliding window |
| **Linked List** | 03 Linked Lists | Sequential O(n) | insert/delete at known node | Cycle detection, reversal |
| **Stack** | 04 Stacks & Queues | LIFO | push, pop, peek | Parentheses, DFS, monotonic stack |
| **Queue** | 04 Stacks & Queues | FIFO | enqueue, dequeue | BFS, level order |
| **Hash Table** | 09 Hashing | Key O(1) avg | put, get, remove | Two sum, frequency, dedup |

### Linear structure relationships

```
Array/List:  [a] [b] [c] [d]     — contiguous, indexable

Linked List: a → b → c → d       — pointer chain

Stack:       push/pop at top     — LIFO

Queue:       enter rear, exit front — FIFO

Hash Table:  key ──► bucket      — no inherent order
```

### When you see these signals → think linear

| Signal | Structure |
|--------|-----------|
| "In order", "subarray", "contiguous" | Array + two pointers / sliding window |
| "Reverse", "cycle", "middle node" | Linked list |
| "Matching brackets", "undo", "next greater" | Stack |
| "Level by level", "shortest path in unweighted graph" | Queue (BFS) |
| "Have I seen this?", "count frequency", "index of complement" | Hash table |

## Non-Linear Data Structures

Elements are **not** in a single sequence — they branch or connect in multiple directions.

| Structure | Module | Shape | Key operations | Typical use |
|-----------|--------|-------|----------------|-------------|
| **Tree** | 06 Trees | Hierarchical | traverse, insert (BST) | BST search, LCA, height |
| **Graph** | 05 Graphs | Nodes + edges | BFS, DFS, shortest path | Connectivity, cycles, topo sort |
| **Trie** | 07 Trie | Character tree | insert, prefix search | Dictionary, autocomplete |
| **Heap** | 08 Heap | Complete binary tree | push, pop, peek | Top-K, priority queue |

### Non-linear structure relationships

```
Binary Tree:       Graph:           Trie (prefixes):

      8            A ── B          root
     / \           |    |           |
    4   12         C ── D           c
   / \                  \            |
  2   6                  E           a
                                      / \
                                     t*  r*
```

### When you see these signals → think non-linear

| Signal | Structure |
|--------|-----------|
| "Binary tree", "BST", "lowest ancestor" | Tree |
| "Connected", "path between", "dependencies" | Graph |
| "Prefix", "dictionary words", "autocomplete" | Trie |
| "K largest", "K smallest", "merge K sorted" | Heap |

## Complexity at a Glance

| Structure | Search | Insert | Delete | Notes |
|-----------|--------|--------|--------|-------|
| Array (unsorted) | O(n) | O(1) end | O(n) | Cache-friendly |
| Sorted array | O(log n) | O(n) | O(n) | Binary search |
| Linked list | O(n) | O(1)* | O(1)* | *at known node |
| Stack / Queue | — | O(1) | O(1) | Restricted access |
| Hash table | O(1) avg | O(1) avg | O(1) avg | No order |
| BST (balanced) | O(log n) | O(log n) | O(log n) | Ordered |
| Trie | O(L) | O(L) | O(L) | L = key length |
| Heap | — | O(log n) | O(log n) | Peek O(1) |
| Graph (adj list) | O(V+E) BFS/DFS | O(1) edge add | O(E) | Depends on representation |

## Module Map

| Module | Topic | Category |
|--------|-------|----------|
| 01 | Complexity | Analysis framework |
| 02 | Lists | Linear |
| 03 | Linked Lists | Linear |
| 04 | Stacks & Queues | Linear |
| 05 | Graphs | Non-linear |
| 06 | Trees | Non-linear |
| 07 | Trie | Non-linear |
| 08 | Heap | Non-linear |
| 09 | Hashing | Linear (hash-based) |
| 10 | Summary | Review |

## Choosing a Structure — Interview Framework

1. **Read the problem** — what operations dominate? (lookup, insert, traverse, min/max)
2. **Identify constraints** — size, ordering, memory, online vs offline
3. **Match operations to structure** — use the tables above
4. **Consider hybrids** — hash map + linked list (LRU), heap + hash, trie + DFS
5. **State complexity** — always mention time and space Big O

```python
# Example: "Find k largest elements"
# → Don't sort entire array if k is small
# → Use size-k min-heap: O(n log k)

import heapq

def k_largest(nums: list[int], k: int) -> list[int]:
    heap: list[int] = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted(heap, reverse=True)
```

## Key Takeaway

**Linear** structures excel at sequential processing and O(1) hash lookups. **Non-linear** structures model hierarchy (trees, heaps), connectivity (graphs), and prefixes (tries). Match the problem's dominant operation to the right family first — then pick the specific structure.
