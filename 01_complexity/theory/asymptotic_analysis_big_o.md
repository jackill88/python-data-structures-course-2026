# Introduction to Asymptotic Analysis and Big O

**Asymptotic analysis** describes how an algorithm's resource usage grows as input size `n` → ∞. **Big O** notation expresses an **upper bound** on worst-case growth.

## What Big O means

`f(n) = O(g(n))` means: for large enough `n`, `f(n)` is bounded above by a constant multiple of `g(n)`.

In interviews, "the algorithm is O(n)" means worst-case time grows **at most linearly** with input size.

```python
def linear_search(arr: list[int], target: int) -> int:
  for i, val in enumerate(arr):
    if val == target:
      return i
  return -1
# Worst case: check all n elements → O(n)
# Best case: target at index 0 → O(1)
```

## Drop constants and lower-order terms

```python
# 3n² + 10n + 5 → O(n²)
# 500n + 1000   → O(n)
# 7             → O(1)
```

Only the **fastest-growing term** matters at scale.

## Common complexity classes

| Big O | Name | Example |
|-------|------|---------|
| O(1) | Constant | Index into array by position |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Single scan |
| O(n log n) | Linearithmic | Merge sort |
| O(n²) | Quadratic | Nested loops over n |
| O(2ⁿ) | Exponential | Generate all subsets |

```python
def binary_search(arr: list[int], target: int) -> int:
  lo, hi = 0, len(arr) - 1
  while lo <= hi:
    mid = (lo + hi) // 2
    if arr[mid] == target:
      return mid
    if arr[mid] < target:
      lo = mid + 1
    else:
      hi = mid - 1
  return -1
# Each step halves search space → O(log n)
```

## Space complexity

Big O applies to **memory** too. An in-place swap uses O(1) extra space; building a new list uses O(n).

```python
def duplicate(arr: list[int]) -> list[int]:
  return [x for x in arr]   # O(n) time and space
```

## Rules of thumb

- Sequential statements: **add** complexities, keep dominant term.
- Nested blocks: **multiply** complexities.
- `log n` often appears when you **divide** the problem size each step.

## Interview phrasing

> "We iterate the array once and do hash map lookups in O(1), so overall time is O(n) and extra space is O(n) for the map."

## Key takeaway

Big O is a **worst-case upper bound** on growth rate. Express it using the dominant term, without constants.
