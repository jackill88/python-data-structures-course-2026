# Dictionary vs Set

Python's `dict` and `set` are both hash-based, but they serve different purposes. Using the right one keeps code clear and efficient.

## Core Difference

| | `dict` | `set` |
|---|--------|-------|
| Stores | Key → value pairs | Unique keys only |
| Literal | `{"a": 1, "b": 2}` | `{1, 2, 3}` |
| Primary use | Lookup, counting, mapping | Membership, deduplication |
| Values | Yes | No (or think of value as `True`) |

```python
# dict — associate data with keys
ages: dict[str, int] = {"alice": 30, "bob": 25}

# set — track presence
visited: set[str] = {"alice", "bob"}
print("alice" in visited)  # True
```

## When to Use `dict`

### Index mapping

```python
def two_sum_indices(nums: list[int], target: int) -> tuple[int, int] | None:
    idx: dict[int, int] = {}
    for i, x in enumerate(nums):
        if target - x in idx:
            return idx[target - x], i
        idx[x] = i
    return None
```

### Frequency counting

```python
freq: dict[str, int] = {}
for word in ["cat", "dog", "cat"]:
    freq[word] = freq.get(word, 0) + 1
```

### Grouping

```python
from collections import defaultdict

groups: dict[int, list[str]] = defaultdict(list)
for w in ["cat", "dog", "bat"]:
    groups[len(w)].append(w)
```

### Memoization (DP)

```python
memo: dict[tuple[int, int], int] = {}

def dp(i: int, j: int) -> int:
    if (i, j) in memo:
        return memo[(i, j)]
    # ... compute ...
    memo[(i, j)] = result
    return result
```

## When to Use `set`

### Duplicate detection

```python
def has_duplicate(nums: list[int]) -> bool:
    return len(nums) != len(set(nums))
```

### Set operations

```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a & b)   # intersection → {2, 3}
print(a | b)   # union → {1, 2, 3, 4}
print(a - b)   # difference → {1}
```

### Graph visited tracking

```python
def dfs(node: str, graph: dict[str, list[str]], visited: set[str]) -> None:
    if node in visited:
        return
    visited.add(node)
    for neighbor in graph[node]:
        dfs(neighbor, graph, visited)
```

## Converting Between Them

```python
# set from dict keys
counts = {"a": 2, "b": 1}
keys = set(counts)  # {'a', 'b'}

# dict as set (values ignored)
as_set: dict[int, None] = dict.fromkeys([1, 2, 2, 3])
print(as_set)  # {1: None, 2: None, 3: None}

# Counter is a dict subclass
from collections import Counter
c = Counter("aab")
print(type(c))  # <class 'Counter'>
```

## `dict` vs `set` — Same Complexity

Both offer O(1) average insert, lookup, and delete.

| Operation | `dict` | `set` |
|-----------|--------|-------|
| `x in container` | O(1) avg (key) | O(1) avg |
| Add | `d[k] = v` | `s.add(x)` |
| Remove | `del d[k]` | `s.discard(x)` |

## Common Mistakes

```python
# WRONG: using list for membership in a loop — O(n) per check
seen_list: list[int] = []
if x in seen_list:  # O(n)!
    ...

# RIGHT: use set — O(1) average
seen_set: set[int] = set()
if x in seen_set:
    ...
```

```python
# WRONG: dict when you only need membership
present: dict[int, bool] = {}
present[x] = True

# RIGHT: set is clearer
present_set: set[int] = set()
present_set.add(x)
```

## Interview Decision Guide

| Question signal | Use |
|-----------------|-----|
| "Find indices", "count occurrences", "map X to Y" | `dict` |
| "Duplicate?", "visited?", "unique elements" | `set` |
| "Union / intersection of collections" | `set` |
| "Cache computed results" | `dict` (memo) |

## Key Takeaway

Use **`dict`** when you need to **store and retrieve values** by key. Use **`set`** when you only need to know **whether a key exists**. Both are hash tables under the hood.

> **Note (Python 3.15+):** See the [frozendict footnote](what_is_a_hash_table.md#key-takeaway) in *What Is a Hash Table?* for using immutable mappings as hashable keys in dicts and sets.
