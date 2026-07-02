from __future__ import annotations

from typing import Iterable, List, Optional


class ListNode:
    """Singly linked list node."""

    def __init__(self, val: int = 0, next: Optional[ListNode] = None):
        self.val = val
        self.next = next

    @classmethod
    def from_list(cls, values: Iterable[int]) -> Optional[ListNode]:
        head = None
        tail = None
        for value in values:
            node = cls(value)
            if head is None:
                head = node
                tail = node
            else:
                tail.next = node  # type: ignore[union-attr]
                tail = node
        return head

    def to_list(self) -> List[int]:
        result: List[int] = []
        current: Optional[ListNode] = self
        while current:
            result.append(current.val)
            current = current.next
        return result


class DoublyListNode:
    """Doubly linked list node."""

    def __init__(
        self,
        val: int = 0,
        prev: Optional[DoublyListNode] = None,
        next: Optional[DoublyListNode] = None,
    ):
        self.val = val
        self.prev = prev
        self.next = next

    @classmethod
    def from_list(cls, values: Iterable[int]) -> Optional[DoublyListNode]:
        head = None
        tail = None
        for value in values:
            node = cls(value)
            if head is None:
                head = node
                tail = node
            else:
                tail.next = node  # type: ignore[union-attr]
                node.prev = tail
                tail = node
        return head

    def to_list(self) -> List[int]:
        result: List[int] = []
        current: Optional[DoublyListNode] = self
        while current:
            result.append(current.val)
            current = current.next
        return result
