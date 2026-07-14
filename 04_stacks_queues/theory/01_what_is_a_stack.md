# What Is a Stack?

A **stack** is a linear data structure that follows **Last-In, First-Out (LIFO)** ordering. The most recently added element is always the first one removed.

Think of a stack of plates: you add and remove from the **top** only.

## Core Operations

| Operation | Description | Typical Time |
|-----------|-------------|--------------|
| `push(x)` | Add `x` to the top | O(1) |
| `pop()` | Remove and return the top element | O(1) |
| `peek()` / `top()` | View the top without removing | O(1) |
| `is_empty()` | Check if the stack has no elements | O(1) |
| `size()` | Return the number of elements | O(1) |

## Why Stacks Matter in Interviews

Stacks model **nested** or **reversible** processes:

- **Matching brackets** — push opening brackets, pop when closing brackets arrive
- **Function call stack** — each call is pushed; returns pop frames
- **Undo/redo** — most recent action is undone first
- **DFS on graphs/trees** — explicit stack replaces recursion
- **Monotonic stack** — maintain increasing/decreasing order for "next greater element" problems

## Python's Built-in Stack

Python lists work well as stacks because `append` and `pop` from the end are amortized O(1):

```python
stack: list[int] = []

stack.append(10)   # push
stack.append(20)
stack.append(30)

print(stack[-1])   # peek → 30
print(stack.pop()) # pop  → 30
print(stack.pop()) # pop  → 20
print(len(stack))  # size → 1
```

Use `collections.deque` when you need **thread-safe** or **O(1) pops from both ends**; for a pure stack, a list is fine.

## Real-World Analogy

```
push(1)  push(2)  push(3)
  |         |         |
 [1]  →   [1,2]  → [1,2,3]   ← top
```

After `pop()` → `[1, 2]` with top `2`.

## Interview Tips

1. **Ask about empty stack** — `pop()` on empty should raise an error or return a sentinel; clarify expected behavior.
2. **Stack vs queue** — stack = LIFO (depth-first feel); queue = FIFO (breadth-first feel).
3. **Two-stack patterns** — implement a queue with two stacks, or sort a stack with only one extra stack.
4. **Monotonic stack** — when you see "next greater/smaller element," think stack.

## Common Complexity

- All basic operations: **O(1)** amortized with a dynamic array
- Space: **O(n)** for `n` stored elements
