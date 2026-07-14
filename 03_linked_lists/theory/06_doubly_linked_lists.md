# Doubly Linked Lists

A **doubly linked list** node has two pointers: `prev` and `next`. You can traverse **forward and backward**.

## Structure

```
None <-> +-----+ <-> +-----+ <-> +-----+ <-> None
         |  3  |     |  7  |     |  9  |
         +-----+     +-----+     +-----+
           head                    tail
```

## Node definition

```python
from shared.linked_list import DoublyListNode

dll = DoublyListNode.from_list([3, 7, 9])
print(dll.to_list())   # [3, 7, 9]
```

Manual construction:

```python
from typing import Optional
from shared.linked_list import DoublyListNode


def build_dll() -> Optional[DoublyListNode]:
  head = DoublyListNode(3)
  mid = DoublyListNode(7)
  tail = DoublyListNode(9)

  head.next = mid
  mid.prev = head
  mid.next = tail
  tail.prev = mid
  return head
```

## Forward and backward traversal

```python
def forward(head: Optional[DoublyListNode]) -> list[int]:
  result: list[int] = []
  current = head
  while current:
    result.append(current.val)
    current = current.next
  return result


def backward(tail: Optional[DoublyListNode]) -> list[int]:
  result: list[int] = []
  current = tail
  while current:
    result.append(current.val)
    current = current.prev
  return result
```

## Insert after a node — O(1)

```python
def insert_after(node: DoublyListNode, val: int) -> DoublyListNode:
  new_node = DoublyListNode(val)
  new_node.next = node.next
  new_node.prev = node
  if node.next:
    node.next.prev = new_node
  node.next = new_node
  return new_node
```

## Delete a node (given reference) — O(1)

```python
def delete_node(node: DoublyListNode) -> None:
  if node.prev:
    node.prev.next = node.next
  if node.next:
    node.next.prev = node.prev
  node.prev = node.next = None
```

## Complexity

| Operation | Time |
|-----------|------|
| Traverse forward/back | O(n) |
| Insert after/before known node | O(1) |
| Delete known node | O(1) |
| Search | O(n) |
| Access by index | O(n) |

## Memory cost

Each node stores **two** pointers instead of one — more memory per element than a singly linked list.

## Key takeaway

Doubly linked lists trade **extra memory** for **bidirectional traversal** and **O(1) deletion** when you have a direct node reference.
