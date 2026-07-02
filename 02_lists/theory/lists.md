# Lists

A **list** is an ordered, mutable collection of items. In Python, lists are the default sequential structure for interview problems.

## Creating and accessing

```python
nums = [10, 20, 30, 40, 50]

print(nums[0])      # 10 — first element
print(nums[-1])     # 50 — last element
print(nums[1:4])    # [20, 30, 40] — slice (end exclusive)
print(len(nums))    # 5
```

## Mutability

Lists can be changed in place — unlike strings or tuples.

```python
nums = [1, 2, 3]
nums[0] = 99
nums.append(4)
nums.insert(1, 7)   # [99, 7, 2, 3, 4]
nums.pop()          # removes and returns last → 4
print(nums)         # [99, 7, 2, 3]
```

## Iteration patterns

```python
def sum_list(arr: list[int]) -> int:
  total = 0
  for x in arr:
    total += x
  return total

def sum_with_index(arr: list[int]) -> int:
  total = 0
  for i in range(len(arr)):
    total += arr[i]
  return total

# enumerate gives index and value together
for i, val in enumerate([10, 20, 30]):
  print(i, val)
```

## Common operations and complexity

| Operation | Example | Average time |
|-----------|---------|--------------|
| Access by index | `arr[i]` | O(1) |
| Append | `arr.append(x)` | O(1) amortized |
| Pop end | `arr.pop()` | O(1) |
| Insert at index | `arr.insert(i, x)` | O(n) |
| Delete at index | `del arr[i]` | O(n) |
| Search (unsorted) | `x in arr` | O(n) |
| Slice copy | `arr[a:b]` | O(b − a) |

## List comprehensions

Concise way to build lists — common in interviews.

```python
squares = [x * x for x in range(10)]
evens = [x for x in nums if x % 2 == 0]

# Build from another list
doubled = [x * 2 for x in nums]
```

## Two-pointer technique

Many list problems use two indices moving toward each other or in the same direction.

```python
def is_palindrome(arr: list[int]) -> bool:
  left, right = 0, len(arr) - 1
  while left < right:
    if arr[left] != arr[right]:
      return False
    left += 1
    right -= 1
  return True
```

## Sorting

```python
nums = [3, 1, 4, 1, 5]
nums.sort()                    # in-place, O(n log n)
sorted_copy = sorted(nums)     # new list
nums.sort(reverse=True)        # descending
```

## Key takeaway

Lists are **ordered, mutable, and indexable**. Know O(1) access and append, O(n) insert/delete in the middle, and practice iteration with indices, `enumerate`, and two pointers.
