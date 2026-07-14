# What Is a Hash Table?

A **hash table** (hash map) stores key–value pairs and supports fast average-case lookup, insertion, and deletion by mapping keys to array indices through a **hash function**.

Think of it as a smart index: instead of scanning every element, you jump directly to the likely bucket.

## Why Hash Tables Matter in Interviews

| Pattern | Hash table role |
|---------|-----------------|
| Two Sum | Store `target - x` → index of `x` |
| Frequency count | `dict[key] += 1` |
| Deduplication | `set` membership in O(1) avg |
| Anagram grouping | Hash normalized key (sorted string) |
| Prefix sum + complement | Map running sum → earliest index |
| Graph node lookup | Map label → node object |

## Core Idea

```
key  →  hash(key)  →  index  →  bucket  →  value
```

```python
# Python dict — production hash table
scores = {"alice": 95, "bob": 87}
print(scores["alice"])   # O(1) average lookup
scores["carol"] = 91    # O(1) average insert
```

## Average vs Worst Case

| Operation | Average | Worst (many collisions) |
|-----------|---------|-------------------------|
| Insert | O(1) | O(n) |
| Search | O(1) | O(n) |
| Delete | O(1) | O(n) |

Worst case happens when all keys collide into one bucket. Good hash functions and resizing keep average performance in practice.

## Hash Table vs Array Indexing

Arrays require keys to be small integers in a dense range (`0..n-1`). Hash tables generalize to **any hashable key**:

```python
# Can't use a string as array index — use dict instead
word_index: dict[str, int] = {}
words = ["cat", "dog", "cat"]
for i, w in enumerate(words):
    if w not in word_index:
        word_index[w] = i

print(word_index)  # {'cat': 0, 'dog': 1}
```

## What Makes a Key Hashable?

In Python, hashable objects have a fixed `__hash__()` and `__eq__()`:

| Hashable | Not hashable |
|----------|--------------|
| `int`, `str`, `tuple` (of hashables) | `list`, `dict`, `set` |
| `frozenset`, `frozendict`[^frozendict] | mutable custom objects |

```python
# OK
valid = {(1, 2): "point"}

# TypeError: unhashable type: 'list'
# invalid = {[1, 2]: "point"}
```

## Load Factor

**Load factor** = `n / capacity` (number of entries / bucket count).

- Higher load factor → more collisions → slower operations
- Most implementations **resize** (double capacity) when load exceeds a threshold (~0.7)

## Interview Tips

1. **Default choice** — if you need fast lookup by key, say "hash map" first.
2. **Clarify ordering** — hash tables do not maintain sorted order (unlike BST).
3. **Space trade-off** — O(n) extra space for O(1) time is the classic trade.
4. **`dict` vs `set`** — values vs membership only (covered later).

## Key Takeaway

A hash table maps keys to buckets via a hash function, giving **O(1) average** insert, search, and delete — the most important interview optimization for lookup-heavy problems.

[^frozendict]: **Python 3.15+** adds a built-in `frozendict` (PEP 814): an immutable, hashable mapping — think `frozenset` for dictionaries. Regular `dict` keys cannot be mutable; when you need a dict-shaped value as a key (e.g. connection config, frozen options bundle), `frozendict` fits hash-based algorithms without copying to a `tuple` of pairs. It is not a `dict` subclass (`isinstance(x, dict)` is `False`), but supports read-only mapping operations and preserves insertion order.

    ```python
    # Immutable config as a hash-table key
    config = frozendict({"host": "localhost", "port": 5432})
    connection_cache: dict[frozendict, str] = {config: "connected"}

    # Safe to use in sets too
    seen_configs: set[frozendict] = {config}
    ```
