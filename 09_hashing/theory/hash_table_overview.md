# Hash Table Overview

This lesson ties together the components of a hash table and maps them to Python's built-in types and common interview workflows.

## Architecture Recap

```
┌─────────────┐     hash()      ┌──────────┐     ┌─────────────┐
│     Key     │ ──────────────► │  Index   │ ──► │   Bucket    │
└─────────────┘     % capacity  └──────────┘     │  (chain or  │
                                                  │   probe)    │
                                                  └─────────────┘
```

| Component | Role |
|-----------|------|
| Hash function | `hash(key) % capacity` → bucket index |
| Buckets | Array of slots |
| Collision resolution | Chaining or open addressing |
| Load factor | Triggers resize when too full |
| Equality | `==` disambiguates keys within a bucket |

## Python Internals (High Level)

- `dict` and `set` use **open addressing** with perturbed probing
- Tables resize when load exceeds ~2/3
- Keys must be hashable; hash and equality must be consistent
- Insertion order is preserved in dicts (Python 3.7+)

```python
d: dict[str, int] = {}
d["z"] = 1
d["a"] = 2
print(list(d.keys()))  # ['z', 'a'] — insertion order, NOT sorted
```

## Common Interview Patterns

### 1. Complement / Two-Sum Family

Store what you need to find later:

```python
def has_pair_with_sum(nums: list[int], target: int) -> bool:
    seen: set[int] = set()
    for x in nums:
        if target - x in seen:
            return True
        seen.add(x)
    return False
```

### 2. Frequency Counting

```python
from collections import Counter

counts = Counter("mississippi")
print(counts.most_common(2))  # [('i', 4), ('s', 4)]
```

### 3. Index Mapping

```python
def first_unique_char(s: str) -> int:
    freq: dict[str, int] = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1
```

### 4. Grouping by Normalized Key

```python
def group_by_length(words: list[str]) -> dict[int, list[str]]:
    groups: dict[int, list[str]] = {}
    for w in words:
        groups.setdefault(len(w), []).append(w)
    return groups
```

### 5. Sliding Window + Hash

Track character counts in current window:

```python
def longest_unique_substring(s: str) -> int:
    last: dict[str, int] = {}
    start = 0
    best = 0

    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)

    return best
```

## `collections` Helpers

| Type | Use when |
|------|----------|
| `Counter` | Frequency counts with `most_common` |
| `defaultdict(list)` | Grouping values by key |
| `defaultdict(int)` | Counting without `.get` boilerplate |
| `OrderedDict` | Rare now — plain `dict` preserves order |

```python
from collections import defaultdict

graph: dict[str, list[str]] = defaultdict(list)
graph["A"].append("B")  # no KeyError on missing "A"
```

## Complexity Cheat Sheet

| Operation | dict / set average |
|-----------|-------------------|
| Insert | O(1) |
| Lookup | O(1) |
| Delete | O(1) |
| Iterate all | O(n) |
| Sort keys | O(n log n) — not a hash table feature |

## When Hash Tables Fail

- Need **sorted order** or **range queries** → BST, sorted array, or tree map
- Need **nearest neighbor** in key space → specialized structures
- Keys are **not hashable** → convert to tuple/frozenset or use different approach

## Key Takeaway

Hash tables combine hashing, buckets, and collision handling into a versatile O(1)-average toolkit. In Python, `dict` and `set` are your primary weapons — know their patterns cold.
