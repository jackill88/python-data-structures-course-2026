# Common Complexity Scenarios

Recognizing patterns speeds up analysis. Here are the situations you will see repeatedly in interviews.

## O(1) — constant

Fixed work regardless of input size.

```python
def first_element(arr: list[int]) -> int:
  return arr[0]

def swap(a: list[int], i: int, j: int) -> None:
  a[i], a[j] = a[j], a[i]
```

## O(log n) — divide search space

Binary search, balanced tree height, repeated halving.

```python
def power_of_two(n: int) -> bool:
  if n < 1:
    return False
  while n % 2 == 0:
    n //= 2
  return n == 1
# Divides n by 2 each iteration → O(log n)
```

## O(n) — single pass

Scan array, build result with one loop, hash map with O(1) lookups per element.

```python
def two_sum_brute(nums: list[int], target: int) -> bool:
  for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
      if nums[i] + nums[j] == target:
        return True
  return False
# O(n²) — brute force pair check

def two_sum_hash(nums: list[int], target: int) -> bool:
  seen: set[int] = set()
  for x in nums:
    if target - x in seen:
      return True
    seen.add(x)
  return False
# O(n) time, O(n) space
```

## O(n log n) — efficient sorting

Merge sort, heap sort, Python's `sorted()` (Timsort).

```python
def kth_largest(nums: list[int], k: int) -> int:
  return sorted(nums, reverse=True)[k - 1]
# O(n log n) due to sorting
```

## O(n²) — nested enumeration

All pairs, bubble sort, simple matrix traversal on n × n grid.

```python
def all_pairs_sum(nums: list[int]) -> list[int]:
  result = []
  for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
      result.append(nums[i] + nums[j])
  return result
# O(n²) pairs
```

## O(n·m) — two different dimensions

Compare every row to every column, grid problems.

```python
def count_matches(grid: list[list[int]], targets: list[int]) -> int:
  count = 0
  for row in grid:
    for t in targets:
      if t in row:
        count += 1
  return count
# n rows, m targets → O(n·m) if `in row` is O(m) use set for O(n+m)
```

## O(2ⁿ) — subsets / brute recursion

Generate all subsets, naive Fibonacci recursion.

```python
def subsets(nums: list[int]) -> list[list[int]]:
  result: list[list[int]] = [[]]
  for num in nums:
    result += [subset + [num] for subset in result]
  return result
# 2^n subsets
```

## Space complexity scenarios

| Pattern | Space |
|---------|-------|
| Few variables | O(1) |
| Output-sized array | O(n) |
| Recursion depth n | O(n) stack |
| Hash map of n items | O(n) |
| n × n matrix | O(n²) |

```python
def factorial(n: int) -> int:
  if n <= 1:
    return 1
  return n * factorial(n - 1)
# O(n) call stack depth
```

## Decision guide

```
Single loop over n?           → O(n)
Binary search / halve n?      → O(log n)
Nested loops over n?          → O(n²) or O(n³)
Sort then scan?               → O(n log n)
Try all subsets/combos?       → O(2ⁿ) or O(n!)
```

## Key takeaway

Map the **code structure** to a known pattern. State both **time** and **space**, and clarify worst vs average case when they differ.
