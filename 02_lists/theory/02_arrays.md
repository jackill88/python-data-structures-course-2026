# Arrays

An **array** is a fixed-size (or resizable-with-cost) structure that stores elements in **contiguous memory**. Each element sits at a predictable offset from the start, enabling O(1) random access by index.

## Core idea

```
Index:  0    1    2    3    4
      +----+----+----+----+----+
Value: | 10 | 20 | 30 | 40 | 50 |
      +----+----+----+----+----+
        ↑
   base address + (index × element_size)
```

Given a base address and element size, the address of `arr[i]` is computed in constant time — no traversal required.

## Static vs dynamic arrays

| Type | Behavior |
|------|----------|
| Static array | Fixed capacity; overflow if full |
| Dynamic array | Grows when full (typically doubles capacity) |

Dynamic arrays **amortize** append cost: occasional O(n) resize, but average O(1) per append.

```python
# Conceptual model — Python lists behave like dynamic arrays internally
class SimpleDynamicArray:
  def __init__(self):
    self._data: list[int] = []
    self._capacity = 0
    self._size = 0

  def append(self, value: int) -> None:
    if self._size == self._capacity:
      self._capacity = max(1, self._capacity * 2)
      # In real implementations, allocate new block and copy
    self._data.append(value)
    self._size += 1
```

## Operations

| Operation | Time | Notes |
|-----------|------|-------|
| Access `arr[i]` | O(1) | Direct offset |
| Update `arr[i] = x` | O(1) | Same |
| Append (dynamic) | O(1) amortized | May resize |
| Insert at front | O(n) | Shift all elements |
| Delete at front | O(n) | Shift remaining |

## Arrays vs linked lists (preview)

- **Arrays**: fast index access, slow middle insert/delete.
- **Linked lists**: slow index access, fast insert/delete at known node.

## Multi-dimensional arrays

A matrix is often a contiguous block or an array of row arrays.

```python
# 3×3 matrix as list of lists
matrix = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9],
]

print(matrix[1][2])  # row 1, col 2 → 6

# Flattened row-major view (conceptual)
flat = [1, 2, 3, 4, 5, 6, 7, 8, 9]
row, col = 1, 2
n_cols = 3
value = flat[row * n_cols + col]  # 6
```

## Cache locality

Contiguous storage means iterating an array sequentially is **cache-friendly** — a reason arrays often outperform linked structures for sequential scans.

```python
def total(arr: list[int]) -> int:
  s = 0
  for x in arr:    # sequential memory access — fast in practice
    s += x
  return s
```

## Key takeaway

Arrays excel at **O(1) random access** thanks to contiguous memory. Dynamic arrays trade occasional resizing for flexible growth. This is the model behind Python's `list`.
