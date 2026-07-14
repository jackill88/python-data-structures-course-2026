# Hash Function

A **hash function** maps keys of arbitrary size to integer indices in a bounded range `[0, capacity)`.

A good hash function is fast, spreads keys uniformly, and is **deterministic** — the same key always produces the same hash.

## Requirements

| Property | Why it matters |
|----------|--------------|
| Deterministic | Same key must land in same bucket every time |
| Uniform distribution | Reduces collisions |
| Fast to compute | Called on every operation |
| Avalanche effect | Small key change → large hash change (ideal) |

## Simple Hash Functions

### Modulo (after integer hash)

```python
def bucket_index(key_hash: int, capacity: int) -> int:
    return key_hash % capacity


capacity = 16
for key in ["cat", "car", "dog"]:
    h = hash(key)  # Python built-in
    print(key, "→", bucket_index(h, capacity))
```

### Polynomial rolling hash (strings)

Common in Rabin–Karp and custom implementations:

```python
def poly_hash(s: str, base: int = 31, mod: int = 10**9 + 7) -> int:
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % mod
    return h


print(poly_hash("abc"))  # deterministic integer
print(poly_hash("abc") == poly_hash("abc"))  # True
```

### Custom object hashing

```python
class Point:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y


p1 = Point(1, 2)
p2 = Point(1, 2)
print(hash(p1) == hash(p2))  # True — equal objects, equal hashes
```

> **Rule:** If `a == b`, then `hash(a) == hash(b)`. The converse is not required (collisions are allowed).

## Compression to Index

```
index = hash(key) % capacity
```

Handle negative hashes in languages without unsigned modulo:

```python
def safe_index(h: int, capacity: int) -> int:
    return h % capacity  # Python's % already returns non-negative for positive capacity
```

## Universal Hashing (Concept)

Pick a hash function at random from a family — guarantees low collision probability regardless of input distribution. Python's `hash()` for strings is seeded per process (hash randomization) for security.

## Bad Hash Function Example

```python
# BAD: only uses last character — "cat" and "bat" always collide
def bad_hash(s: str, capacity: int) -> int:
    return ord(s[-1]) % capacity
```

Clustering many keys into few buckets degrades to O(n) per operation.

## Interview Applications

### Two Sum — hash complement

```python
def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return seen[need], i
        seen[x] = i
    return None
```

### Group anagrams — hash by signature

```python
from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: dict[str, list[str]] = defaultdict(list)
    for w in words:
        key = "".join(sorted(w))  # or tuple(sorted(w))
        groups[key].append(w)
    return list(groups.values())
```

## Key Takeaway

The hash function converts keys to bucket indices. Uniformity and speed determine performance; collisions are expected and handled separately.
