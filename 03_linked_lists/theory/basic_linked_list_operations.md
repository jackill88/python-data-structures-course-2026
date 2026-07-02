# Basic Linked List Operations

The core operations on a singly linked list: **traverse**, **search**, **length**, and **access by position**.

## Length

```python
from typing import Optional
from shared.linked_list import ListNode


def length(head: Optional[ListNode]) -> int:
  count = 0
  current = head
  while current:
    count += 1
    current = current.next
  return count
# Time: O(n), Space: O(1)
```

## Search

```python
def search(head: Optional[ListNode], target: int) -> Optional[ListNode]:
  current = head
  while current:
    if current.val == target:
      return current
    current = current.next
  return None
# Returns node reference or None — O(n)
```

## Get value at index

```python
def get_at(head: Optional[ListNode], index: int) -> Optional[int]:
  current = head
  i = 0
  while current:
    if i == index:
      return current.val
    current = current.next
    i += 1
  return None   # index out of range
```

## Print / convert to Python list

```python
def display(head: Optional[ListNode]) -> str:
  parts: list[str] = []
  current = head
  while current:
    parts.append(str(current.val))
    current = current.next
  return " -> ".join(parts) + " -> None"
```

## Update value at node

If you hold a reference to a node, updating its value is O(1):

```python
def update_value(node: ListNode, new_val: int) -> None:
  node.val = new_val
```

## Find maximum

```python
def find_max(head: Optional[ListNode]) -> Optional[int]:
  if not head:
    return None
  best = head.val
  current = head.next
  while current:
    if current.val > best:
      best = current.val
    current = current.next
  return best
```

## Edge cases checklist

| Case | Handle |
|------|--------|
| Empty list (`head is None`) | Return early / 0 / None |
| Single node | Loop still works |
| Target not found | Return None |
| Invalid index | Return None or raise |

```python
def safe_length(head: Optional[ListNode]) -> int:
  if head is None:
    return 0
  return length(head)
```

## Key takeaway

Most basic operations are **O(n)** because traversal is required. Always check for **empty list** before accessing `head.val` or `head.next`.
