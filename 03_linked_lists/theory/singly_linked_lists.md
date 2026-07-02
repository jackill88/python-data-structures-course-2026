# Singly Linked Lists

A **singly linked list** is a chain of nodes where each node stores a **value** and a **pointer** (`next`) to the following node. The list is accessed via a **head** reference.

## Structure

```
head
  ↓
+-----+    +-----+    +-----+    +------+
|  3  | -> |  7  | -> |  9  | -> | None |
+-----+    +-----+    +-----+    +------+
```

## Node definition

This course uses the shared `ListNode` class:

```python
from shared.linked_list import ListNode

# Build: 3 -> 7 -> 9
head = ListNode.from_list([3, 7, 9])
print(head.to_list())   # [3, 7, 9]
```

Manual construction:

```python
from typing import Optional
from shared.linked_list import ListNode

def build_manual() -> Optional[ListNode]:
  head = ListNode(3)
  head.next = ListNode(7)
  head.next.next = ListNode(9)
  return head
```

## Traversal

```python
from typing import Optional
from shared.linked_list import ListNode


def print_list(head: Optional[ListNode]) -> None:
  current = head
  while current:
    print(current.val, end=" -> ")
    current = current.next
  print("None")


def to_list(head: Optional[ListNode]) -> list[int]:
  result: list[int] = []
  current = head
  while current:
    result.append(current.val)
    current = current.next
  return result
```

## Complexity snapshot

| Operation | Time |
|-----------|------|
| Access i-th element | O(n) |
| Search | O(n) |
| Insert at head | O(1) |
| Insert at tail (no tail ptr) | O(n) |
| Delete node (with reference) | O(1) |

## Empty list

```python
head: Optional[ListNode] = None

def is_empty(head: Optional[ListNode]) -> bool:
  return head is None
```

## Why linked lists appear in interviews

They test pointer manipulation, edge cases (empty list, single node), and in-place restructuring — skills that transfer to trees and graphs.

## Key takeaway

A singly linked list is defined by **head** and **next** pointers. You cannot jump to index `i` in O(1); you must **walk** the chain.
