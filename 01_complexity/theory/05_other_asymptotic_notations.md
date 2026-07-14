# Other Common Asymptotic Notations

Big O is the interview default, but you should recognize **Θ (Theta)**, **Ω (Omega)**, and occasionally **o** and **ω**.

## Big O — upper bound (worst case)

`f(n) = O(g(n))`: growth is **at most** proportional to `g(n)`.

```python
def search(arr: list[int], target: int) -> bool:
  return target in arr   # O(n) worst case
```

## Ω (Omega) — lower bound (best case)

`f(n) = Ω(g(n))`: growth is **at least** proportional to `g(n)`.

```python
def must_read_all(arr: list[int]) -> int:
  return sum(arr)   # Must touch every element → Ω(n)
```

## Θ (Theta) — tight bound

`f(n) = Θ(g(n))` when `f(n) = O(g(n))` **and** `f(n) = Ω(g(n))`. The algorithm grows **exactly** like `g(n)` (up to constants).

```python
def count_elements(arr: list[int]) -> int:
  count = 0
  for _ in arr:
    count += 1
  return count
# Always n iterations → Θ(n), also O(n) and Ω(n)
```

## Comparing the three

| Notation | Meaning | Analogy |
|----------|---------|---------|
| O(g) | ≤ g | At most this fast |
| Ω(g) | ≥ g | At least this slow |
| Θ(g) | = g | Exactly this rate |

## Little-o and little-ω (less common)

- `f(n) = o(g(n))`: strictly slower than `g(n)` (ratio → 0).
- `f(n) = ω(g(n))`: strictly faster than `g(n)`.

Rarely required in interviews but useful for precision.

## When each matters

```python
# Quickselect average case: O(n), worst case: O(n²)
# Say: "O(n²) worst-case time" or "O(n) average with O(n²) worst"

# Merge sort: always n log n comparisons
# Say: "Θ(n log n) time" — tight bound for all cases
```

## Interview tip

- Use **O** for safe worst-case claims.
- Use **Θ** when the bound is tight in all cases (e.g., scanning an array once).
- Mention **Ω** when proving a problem **requires** a minimum amount of work (e.g., must examine every element to find max).

## Key takeaway

**O** = ceiling, **Ω** = floor, **Θ** = both match. Most answers use O; use Θ when growth is exact.
