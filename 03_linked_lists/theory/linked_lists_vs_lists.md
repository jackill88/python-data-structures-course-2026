# Linked Lists vs Lists

Choosing between a Python `list` (dynamic array) and a linked list depends on which operations dominate.

## Comparison table

| Operation | Python `list` | Singly linked list |
|-----------|---------------|-------------------|
| Access by index | O(1) | O(n) |
| Search | O(n) | O(n) |
| Insert at head | O(n) | O(1) |
| Insert at tail | O(1) amortized | O(n) without tail pointer |
| Insert at middle | O(n) | O(1) if node given |
| Delete at head | O(n) | O(1) |
| Memory | Contiguous refs | Extra pointer per node |

## Access pattern

```python
# List — O(1) random access
arr = [10, 20, 30, 40]
print(arr[2])   # 30

# Linked list — must traverse
from shared.linked_list import ListNode

head = ListNode.from_list([10, 20, 30, 40])
node = head
for _ in range(2):
  node = node.next
print(node.val)   # 30 — O(n) to reach index 2
```

## Insertion trade-off

```python
from typing import Optional
from shared.linked_list import ListNode

# List: insert at front shifts all elements — O(n)
arr.insert(0, 99)

# Linked list: insert at head — O(1)
def prepend(head: Optional[ListNode], val: int) -> ListNode:
  new_node = ListNode(val)
  new_node.next = head
  return new_node
```

## Memory layout

- **List**: one contiguous array of references; cache-friendly for scans.
- **Linked list**: nodes scattered in memory; each node stores data + pointer(s).

```python
# Linked list uses more memory per element (pointer overhead)
# but no reallocation/copy on growth
```

## When interviews use linked lists

Problems that require **in-place reordering**, **cycle detection**, or **O(1) insertion after a known node** are often framed with linked lists — even though a Python list could simulate them.

```python
def reverse_in_place(head):
  """Pointer rewiring — natural on linked lists."""
  prev = None
  current = head
  while current:
    nxt = current.next
    current.next = prev
    prev = current
    current = nxt
  return prev
```

## When to prefer Python list

- Need frequent index access
- Two-pointer problems on arrays
- Building output sequentially with append
- Sorting (lists have O(n log n) built-in sort)

## Key takeaway

**Lists** win on random access and cache locality. **Linked lists** win when you already have a node reference and need O(1) insert/delete there — or when the problem is explicitly about pointer manipulation.
