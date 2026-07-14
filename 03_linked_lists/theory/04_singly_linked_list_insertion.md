# Singly Linked List Insertion

Inserting into a singly linked list means rewiring `next` pointers. Position matters: head, tail, or after a given node.

## Insert at head — O(1)

```python
from typing import Optional
from shared.linked_list import ListNode


def insert_at_head(head: Optional[ListNode], val: int) -> ListNode:
  new_node = ListNode(val)
  new_node.next = head
  return new_node   # new head

# Before: None <- head(7) -> 9
# After:  None <- new(3) -> 7 -> 9
```

## Insert at tail — O(n) without tail pointer

```python
def insert_at_tail(head: Optional[ListNode], val: int) -> ListNode:
  new_node = ListNode(val)
  if head is None:
    return new_node
  current = head
  while current.next:
    current = current.next
  current.next = new_node
  return head
```

## Insert at tail — O(1) with tail pointer

```python
class LinkedList:
  def __init__(self):
    self.head: Optional[ListNode] = None
    self.tail: Optional[ListNode] = None

  def append(self, val: int) -> None:
    node = ListNode(val)
    if self.tail is None:
      self.head = self.tail = node
    else:
      self.tail.next = node
      self.tail = node
```

## Insert after a given node — O(1)

Assumes you already have a reference to the predecessor node.

```python
def insert_after(node: ListNode, val: int) -> None:
  new_node = ListNode(val)
  new_node.next = node.next
  node.next = new_node
```

## Insert at index

```python
def insert_at_index(head: Optional[ListNode], index: int, val: int) -> Optional[ListNode]:
  if index == 0:
    return insert_at_head(head, val)
  if head is None:
    return None   # invalid index

  current = head
  for _ in range(index - 1):
    if current.next is None:
      return head   # index out of range
    current = current.next

  new_node = ListNode(val)
  new_node.next = current.next
  current.next = new_node
  return head
```

## Order of pointer updates

When splicing a node in, **set `new_node.next` before `prev.next = new_node`** to avoid losing the rest of the list.

```python
# Correct
new_node.next = current.next
current.next = new_node

# Wrong — loses reference to rest of list
# current.next = new_node
# new_node.next = current.next
```

## Key takeaway

- **Head insert**: O(1), return new head.
- **Tail insert**: O(n) or O(1) with tail pointer.
- **After known node**: O(1). Watch pointer order when splicing.
