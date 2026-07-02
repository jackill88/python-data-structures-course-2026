# Singly vs Doubly Linked Lists

Both structures chain nodes with pointers, but the number of pointers changes what operations are easy.

## Side-by-side

| Feature | Singly linked | Doubly linked |
|---------|---------------|---------------|
| Pointers per node | 1 (`next`) | 2 (`prev`, `next`) |
| Memory overhead | Lower | Higher |
| Forward traversal | Yes | Yes |
| Backward traversal | No | Yes |
| Delete given node | Need predecessor | O(1) with node ref |
| Implementation complexity | Simpler | More pointer updates |

## Singly linked — simpler, less memory

```python
from shared.linked_list import ListNode

# Delete node when you only have singly-linked node (copy trick if tail allowed)
# Standard approach: need previous pointer
def delete_singly_node(head: ListNode, target: ListNode):
  if head == target:
    return head.next
  current = head
  while current.next and current.next != target:
    current = current.next
  if current.next:
    current.next = current.next.next
  return head
```

## Doubly linked — easier deletion and backward walk

```python
from shared.linked_list import DoublyListNode


def delete_doubly_node(node: DoublyListNode) -> None:
  if node.prev:
    node.prev.next = node.next
  else:
    # node was head — caller must update head reference
    pass
  if node.next:
    node.next.prev = node.prev
```

## When interviews use singly linked

- Reverse a list
- Detect a cycle (Floyd's algorithm)
- Merge two sorted lists
- Find middle (slow/fast pointers)

```python
def has_cycle(head) -> bool:
  slow = fast = head
  while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
      return True
  return False
```

## When doubly linked helps

- LRU cache design (move nodes in O(1))
- Palindrome check from both ends
- Browser back/forward navigation (conceptual)

```python
def is_palindrome_dll(head, tail) -> bool:
  while head and tail and head != tail and head.prev != tail:
    if head.val != tail.val:
      return False
    head = head.next
    tail = tail.prev
  return True
```

## Choosing in practice

```
Need backward traversal or O(1) delete with only node ref?
  → Doubly linked

Minimize memory and problem is forward-only?
  → Singly linked

Default in coding interviews?
  → Singly linked (ListNode)
```

## Key takeaway

**Singly linked** lists are simpler and use less memory — default for most interview problems. **Doubly linked** lists add `prev` pointers for backward traversal and cleaner O(1) deletion at the cost of extra space and bookkeeping.
