# Hash Table Operations — Add, Remove, Search

This lesson walks through each core operation with complete Python code and complexity analysis.

## Search (Lookup)

```python
def search_chained(buckets: list[list[tuple[object, object]]], key: object) -> object | None:
    idx = hash(key) % len(buckets)
    for k, v in buckets[idx]:
        if k == key:
            return v
    return None
```

**Steps:** hash → index → scan bucket → compare keys with `==`.

```python
# Using Python dict
phonebook = {"alice": "555-0100", "bob": "555-0200"}
print(phonebook.get("alice"))       # 555-0100
print(phonebook.get("carol", "N/A"))  # N/A — default if missing
```

| Case | Time |
|------|------|
| Average (short chain) | O(1) |
| Worst (all keys in one bucket) | O(n) |

## Add (Insert / Update)

```python
def add_chained(
    buckets: list[list[tuple[object, object]]],
    key: object,
    value: object,
) -> None:
    idx = hash(key) % len(buckets)
    bucket = buckets[idx]

    for i, (k, _) in enumerate(bucket):
        if k == key:
            bucket[i] = (key, value)  # update existing
            return

    bucket.append((key, value))  # new key
```

### Set add (membership structure)

```python
seen: set[int] = set()
for x in [1, 2, 2, 3]:
    seen.add(x)
print(seen)  # {1, 2, 3}
```

## Remove (Delete)

```python
def remove_chained(
    buckets: list[list[tuple[object, object]]],
    key: object,
) -> bool:
    idx = hash(key) % len(buckets)
    bucket = buckets[idx]

    for i, (k, _) in enumerate(bucket):
        if k == key:
            del bucket[i]
            return True
    return False
```

```python
counts: dict[str, int] = {"a": 1, "b": 2}
del counts["a"]
counts.pop("c", None)  # safe delete with default
```

## Combined Example — Frequency Map

```python
def char_frequency(s: str) -> dict[str, int]:
    freq: dict[str, int] = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


print(char_frequency("interview"))  # {'i': 2, 'n': 1, 't': 2, ...}
```

## Combined Example — Subarray Sum Equals K

Prefix sum + hash map counts occurrences:

```python
def subarray_sum(nums: list[int], k: int) -> int:
    count = 0
    running = 0
    freq: dict[int, int] = {0: 1}

    for x in nums:
        running += x
        count += freq.get(running - k, 0)
        freq[running] = freq.get(running, 0) + 1

    return count


print(subarray_sum([1, 1, 1], 2))  # 2
```

## Operation Summary

| Operation | Python dict | Python set | Average time |
|-----------|-------------|------------|--------------|
| Search / `in` | `key in d`, `d.get(k)` | `x in s` | O(1) |
| Add | `d[k] = v`, `d.setdefault` | `s.add(x)` | O(1) |
| Remove | `del d[k]`, `d.pop(k)` | `s.discard(x)`, `s.remove(x)` | O(1) |
| Iterate | `d.items()`, `d.keys()` | `for x in s` | O(n) |

## Common Pitfalls

1. **Mutating a key** while it is in the table — keys must be immutable.
2. **Using a list as dict key** — `TypeError: unhashable type: 'list'`. Use `tuple(lst)` instead.
3. **Checking membership then accessing** — use one lookup: `if key in d: v = d[key]` or `d.get(key)`.

```python
# Prefer single lookup
if (val := mapping.get(key)) is not None:
    process(val)
```

## Key Takeaway

Search hashes to a bucket and scans for an equal key. Add updates or appends. Remove splices out the entry. All three are **O(1) average** with a good hash function and reasonable load factor.
