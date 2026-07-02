# Measuring Time Complexity of a For Loop

A single loop that runs `n` times and does **constant work** per iteration costs **O(n)** time.

## Count iterations

Let `n = len(arr)`. Each pass through the loop body is one iteration.

```python
def print_all(arr: list[int]) -> None:
  n = len(arr)
  for i in range(n):      # runs n times
    print(arr[i])           # O(1) per iteration
# Total: n × O(1) = O(n)
```

## Loop variable vs input size

The loop bound might be `n`, `2n`, or `n - 1` — all are still **O(n)** because constant factors are ignored.

```python
def double_scan(n: int) -> int:
  total = 0
  for i in range(2 * n):    # 2n iterations → O(n)
    total += 1
  return total
```

## Early termination

If the loop can stop before visiting all elements, state whether you analyze **worst**, **average**, or **best** case.

```python
def has_target(arr: list[int], target: int) -> bool:
  for x in arr:             # worst case: n iterations
    if x == target:
      return True           # best case: O(1)
  return False
# Worst-case time: O(n)
```

## Non-constant work inside the loop

If each iteration does O(k) work, total time is O(n × k). When `k` depends on `n`, multiply the complexities.

```python
def reverse_copy(arr: list[int]) -> list[int]:
  result = []
  for i in range(len(arr) - 1, -1, -1):   # n iterations
    result.append(arr[i])                    # O(1) amortized
  return result
# Time: O(n), Space: O(n) for the new list
```

## While loops follow the same rules

```python
def count_down(n: int) -> int:
  steps = 0
  while n > 0:
    n //= 2          # halving n each step → O(log n) iterations
    steps += 1
  return steps
# Time: O(log n)
```

## Key takeaway

For a single loop: **iterations × work per iteration**. One loop over `n` items with O(1) body → **O(n)**.
