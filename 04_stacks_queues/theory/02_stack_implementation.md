# Stack Implementation

You can implement a stack with a **dynamic array** (Python list), a **linked list**, or `collections.deque`. For interviews, know the list-based version cold and understand the linked-list trade-offs.

## Array-Based Stack (Recommended in Python)

```python
class Stack:
    def __init__(self) -> None:
        self._data: list[int] = []

    def push(self, value: int) -> None:
        self._data.append(value)

    def pop(self) -> int:
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self) -> int:
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def size(self) -> int:
        return len(self._data)


# Usage
s = Stack()
s.push(1)
s.push(2)
print(s.peek())  # 2
print(s.pop())   # 2
```

**Pros:** cache-friendly, simple, fast amortized O(1) push/pop.  
**Cons:** occasional O(n) resize (hidden in CPython's list implementation).

## Linked-List Stack

```python
class Node:
    def __init__(self, value: int, nxt: "Node | None" = None) -> None:
        self.value = value
        self.next = nxt


class LinkedStack:
    def __init__(self) -> None:
        self._top: Node | None = None
        self._size = 0

    def push(self, value: int) -> None:
        self._top = Node(value, self._top)
        self._size += 1

    def pop(self) -> int:
        if self._top is None:
            raise IndexError("pop from empty stack")
        value = self._top.value
        self._top = self._top.next
        self._size -= 1
        return value

    def peek(self) -> int:
        if self._top is None:
            raise IndexError("peek from empty stack")
        return self._top.value

    def is_empty(self) -> bool:
        return self._top is None
```

**Pros:** true O(1) per operation, no resize spikes.  
**Cons:** extra pointer memory per node, worse cache locality.

## Min Stack — Classic Interview Variant

Design a stack that supports `push`, `pop`, `top`, and `get_min` in **O(1)**.

```python
class MinStack:
    def __init__(self) -> None:
        self._stack: list[int] = []
        self._mins: list[int] = []  # parallel min-tracking stack

    def push(self, value: int) -> None:
        self._stack.append(value)
        if not self._mins or value <= self._mins[-1]:
            self._mins.append(value)

    def pop(self) -> int:
        value = self._stack.pop()
        if value == self._mins[-1]:
            self._mins.pop()
        return value

    def top(self) -> int:
        return self._stack[-1]

    def get_min(self) -> int:
        return self._mins[-1]
```

**Key idea:** store the current minimum alongside each push, or maintain a separate min stack.

## Valid Parentheses — Canonical Stack Application

```python
def is_valid_parentheses(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return len(stack) == 0


print(is_valid_parentheses("()[]{}"))  # True
print(is_valid_parentheses("([)]"))    # False
```

## Complexity Summary

| Implementation | push | pop | peek | Space |
|----------------|------|-----|------|-------|
| Python list | O(1)* | O(1) | O(1) | O(n) |
| Linked list | O(1) | O(1) | O(1) | O(n) |
| deque | O(1) | O(1) | O(1) | O(n) |

\*Amortized O(1) for dynamic arrays.
