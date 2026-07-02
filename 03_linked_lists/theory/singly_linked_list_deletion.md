# Singly Linked List Deletion

Deletion removes a node by rewiring pointers. Handle **head deletion** separately — it is the most common bug.

## Delete head — O(1)

```python
from typing import Optional
from shared.linked_list import ListNode


def delete_head(head: Optional[ListNode]) -> Optional[ListNode]:
  if head is None:
    return None
  return head.next
```

## Delete by value (first occurrence)

```python
def delete_by_value(head: Optional[ListNode], val: int) -> Optional[ListNode]:
  if head is None:
    return None

  # Special case: remove head
  if head.val == val:
    return head.next

  current = head
  while current.next:
    if current.next.val == val:
      current.next = current.next.next   # skip target
      return head
    current = current.next
  return head   # value not found
# Time: O(n), Space: O(1)
```

## Delete at index

```python
def delete_at_index(head: Optional[ListNode], index: int) -> Optional[ListNode]:
  if head is None or index < 0:
    return head

  if index == 0:
    return head.next

  current = head
  for _ in range(index - 1):
    if current.next is None:
      return head
    current = current.next

  if current.next:
    current.next = current.next.next
  return head
```

## Delete entire list

```python
def clear(head: Optional[ListNode]) -> None:
  while head:
    nxt = head.next
    head.next = None   # optional: break links for GC
    head = nxt
```

## Delete all occurrences of a value

```python
def delete_all(head: Optional[ListNode], val: int) -> Optional[ListNode]:
  dummy = ListNode(0, head)
  prev = dummy
  current = head

  while current:
    if current.val == val:
      prev.next = current.next
    else:
      prev = current
    current = current.next

  return dummy.next
```

## Dummy head technique

A **sentinel (dummy) node** before the real head simplifies deletion when the head itself might be removed.

```python
def delete_with_dummy(head: Optional[ListNode], val: int) -> Optional[ListNode]:
  dummy = ListNode(0, head)
  current = dummy
  while current.next:
    if current.next.val == val:
      current.next = current.next.next
      break
    current = current.next
  return dummy.next
```

## Key takeaway

Always consider whether the **head** is being deleted. Use a **dummy node** when multiple head removals are possible. Never lose the reference to `head.next` before rewiring.
