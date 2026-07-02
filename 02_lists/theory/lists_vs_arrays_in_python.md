# Lists vs Arrays in Python

Python's built-in `list` is **not** a traditional fixed-size array — it is a **dynamic array** that behaves like a list interface with array-like performance characteristics.

## What Python calls a "list"

```python
nums: list[int] = [1, 2, 3]
nums.append(4)       # grows automatically
nums[0] = 10         # O(1) random access
```

Under the hood (CPython), `list` stores references to objects in a **contiguous over-allocated array**. Appends are amortized O(1); inserts in the middle cost O(n) due to shifting.

## `list` vs `array.array`

For homogeneous numeric data, the `array` module stores compact binary data:

```python
import array

# 'i' = signed int; more memory-efficient than list of ints
int_array = array.array("i", [1, 2, 3, 4, 5])
int_array.append(6)
print(int_array[2])   # 3 — still O(1) access
```

| Feature | `list` | `array.array` |
|---------|--------|---------------|
| Element types | Any objects | One C type |
| Memory | References + objects | Compact buffer |
| Methods | Rich API | Limited |
| Interview use | Default choice | Rare |

## `list` vs NumPy arrays (when relevant)

```python
# NumPy — outside standard library but common in data contexts
# import numpy as np
# a = np.array([1, 2, 3])   # fixed type, vectorized ops
```

For coding interviews (unless specified), use plain `list`.

## Mental model for interviews

Treat Python `list` as a **dynamic array**:

```python
def access_and_update(arr: list[int]) -> None:
  x = arr[0]        # O(1)
  arr[-1] = 42      # O(1)

def insert_middle(arr: list[int], index: int, value: int) -> None:
  arr.insert(index, value)   # O(n) — elements shift right

def delete_middle(arr: list[int], index: int) -> None:
  del arr[index]             # O(n) — elements shift left
```

## When lists beat linked structures

```python
# Fast tail append and index access favor list
def build_sequence(n: int) -> list[int]:
  result = []
  for i in range(n):
    result.append(i)   # O(1) amortized each
  return result
```

## When linked lists win (conceptually)

Frequent insert/delete at a **known position** without shifting n elements — but Python has no built-in linked list, so you implement nodes manually (Module 03).

## Common pitfalls

```python
# O(n) — inserting at front in a loop
def slow_build(n: int) -> list[int]:
  arr: list[int] = []
  for i in range(n):
    arr.insert(0, i)   # each insert is O(n) → O(n²) total
  return arr

# O(n) — better
def fast_build(n: int) -> list[int]:
  arr = list(range(n))
  return arr
```

## Key takeaway

In Python interviews, **`list` is your dynamic array**: O(1) index access and tail append, O(n) insert/delete in the middle. Say "array" in complexity analysis when you mean contiguous O(1) access — even though Python calls it `list`.
