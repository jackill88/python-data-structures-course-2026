# Building a Hash Table from Scratch

Implementing a hash table yourself proves you understand the mechanics behind Python's `dict`. We'll build a **chaining** hash map with dynamic resizing.

## Design

```python
class HashTable:
    def __init__(self, capacity: int = 8, load_threshold: float = 0.75) -> None:
        self._capacity = capacity
        self._load_threshold = load_threshold
        self._size = 0
        self._buckets: list[list[tuple[object, object]]] = [[] for _ in range(capacity)]
```

## Helper Methods

```python
    def _index(self, key: object) -> int:
        return hash(key) % self._capacity

    def _load_factor(self) -> float:
        return self._size / self._capacity

    def _resize(self) -> None:
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)  # re-insert into larger table
```

## Put (Insert / Update)

```python
    def put(self, key: object, value: object) -> None:
        idx = self._index(key)
        bucket = self._buckets[idx]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self._size += 1

        if self._load_factor() > self._load_threshold:
            self._resize()
```

## Get (Search)

```python
    def get(self, key: object, default: object = None) -> object:
        idx = self._index(key)
        for k, v in self._buckets[idx]:
            if k == key:
                return v
        return default
```

## Remove (Delete)

```python
    def remove(self, key: object) -> bool:
        idx = self._index(key)
        bucket = self._buckets[idx]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False
```

## Contains

```python
    def __contains__(self, key: object) -> bool:
        return self.get(key, sentinel := object()) is not sentinel
```

## Full Usage Example

```python
ht = HashTable()
ht.put("apple", 3)
ht.put("banana", 5)
ht.put("apple", 7)  # update

print(ht.get("apple"))    # 7
print(ht.get("cherry"))   # None
print("banana" in ht)     # True

ht.remove("banana")
print(ht.get("banana"))   # None
```

## Hash Set from Scratch

A set is a hash map without values — store `None` or use bucket-only keys:

```python
class HashSet:
    def __init__(self, capacity: int = 8) -> None:
        self._map = HashTable(capacity)

    def add(self, key: object) -> None:
        self._map.put(key, True)

    def discard(self, key: object) -> None:
        self._map.remove(key)

    def __contains__(self, key: object) -> bool:
        return key in self._map
```

## Complexity

| Operation | Average | Worst |
|-----------|---------|-------|
| `put` | O(1) | O(n) |
| `get` | O(1) | O(n) |
| `remove` | O(1) | O(n) |
| `resize` | O(n) | O(n) — amortized over inserts |

## When Interviewers Ask "Implement a Hash Map"

1. Describe **array of buckets + chaining**.
2. Mention **hash**, **modulo index**, **equals check** in bucket.
3. Mention **resize** at load factor 0.75.
4. Implement `put`, `get`, `remove`.
5. State average O(1), worst O(n).

## Key Takeaway

A from-scratch hash table is an array of buckets, each holding a chain of `(key, value)` pairs, with rehashing when load factor exceeds a threshold.
