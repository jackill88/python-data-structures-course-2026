# Collisions

A **collision** occurs when two different keys hash to the same bucket. No hash function can avoid all collisions — the table must handle them gracefully.

## Collision Handling Strategies

| Strategy | Idea | Pros | Cons |
|----------|------|------|------|
| **Chaining** | Each bucket holds a linked list (or dynamic array) of entries | Simple, no clustering | Extra pointer overhead |
| **Open addressing** | Probe for next empty slot (linear, quadratic, double hashing) | Cache-friendly, no lists | Clustering, tricky deletion |
| **Robin Hood / Cuckoo** | Advanced probing / relocation | Better worst-case bounds | Complex to implement |

Python's `dict` uses open addressing with a sophisticated probing scheme. For interviews, **chaining** is the easiest to implement from scratch.

## Chaining — Visual

```
Bucket 0:  (alice, 95) → (alyce, 88)
Bucket 1:  empty
Bucket 2:  (bob, 87)
Bucket 3:  (carol, 91)
```

```python
from collections import defaultdict


class ChainedHashMap:
    def __init__(self, capacity: int = 16) -> None:
        self.capacity = capacity
        self.buckets: list[list[tuple[object, object]]] = [[] for _ in range(capacity)]

    def _index(self, key: object) -> int:
        return hash(key) % self.capacity

    def put(self, key: object, value: object) -> None:
        idx = self._index(key)
        for i, (k, _) in enumerate(self.buckets[idx]):
            if k == key:
                self.buckets[idx][i] = (key, value)
                return
        self.buckets[idx].append((key, value))

    def get(self, key: object) -> object | None:
        idx = self._index(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        return None
```

## Open Addressing — Linear Probing Sketch

```python
class LinearProbingMap:
    EMPTY = object()
    DELETED = object()

    def __init__(self, capacity: int = 16) -> None:
        self.keys: list[object] = [self.EMPTY] * capacity
        self.vals: list[object] = [None] * capacity
        self.capacity = capacity

    def _probe(self, key: object) -> int:
        idx = hash(key) % self.capacity
        while self.keys[idx] not in (self.EMPTY, key) and self.keys[idx] is not self.DELETED:
            idx = (idx + 1) % self.capacity
        return idx
```

Deletion in open addressing requires **tombstone** markers (`DELETED`) so probe chains stay intact.

## Load Factor and Resizing

When `n / capacity` exceeds a threshold (often 0.7–0.75), **rehash** into a larger table:

```python
def rehash(self, new_capacity: int) -> None:
    old_items = [(k, v) for bucket in self.buckets for k, v in bucket]
    self.capacity = new_capacity
    self.buckets = [[] for _ in range(new_capacity)]
    for k, v in old_items:
        self.put(k, v)
```

Rehashing is O(n) but amortized O(1) per insert over many operations.

## Collision Probability (Intuition)

With `n` keys and `m` buckets, birthday-paradox math tells us collisions appear sooner than expected. Doubling capacity when load factor grows keeps chains short.

## Interview Impact

| Scenario | Effect |
|----------|--------|
| Few collisions | O(1) average operations |
| All keys collide | O(n) — degrades to linear search in one bucket |
| Adversarial keys | Crafted to collide — why Python randomizes string hashing |

## Key Takeaway

Collisions are normal. **Chaining** stores multiple entries per bucket; **open addressing** probes for alternatives. Resize when load factor grows to keep operations near O(1) average.
