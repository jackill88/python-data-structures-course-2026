# Stacks & Queues Quiz

Test your understanding before tackling the coding challenges. Answers are at the bottom.

---

**1.** Which principle does a stack follow?

- A) First-In, First-Out (FIFO)
- B) Last-In, First-Out (LIFO)
- C) First-In, Last-Out (FILO) only for strings
- D) Random access ordering

---

**2.** What is the time complexity of `push` and `pop` on a Python list used as a stack?

- A) O(n) for both
- B) O(1) amortized for both
- C) O(log n) for push, O(1) for pop
- D) O(1) for push, O(n) for pop

---

**3.** Why should you avoid `list.pop(0)` for queue operations?

- A) It raises a TypeError
- B) It removes from the wrong end
- C) It is O(n) because remaining elements shift left
- D) Lists cannot store integers

---

**4.** Which Python type is the standard choice for an efficient queue?

- A) `set`
- B) `tuple`
- C) `collections.deque`
- D) `dict`

---

**5.** In the valid-parentheses problem, when should you return `False` immediately?

- A) When you see an opening bracket
- B) When the stack is empty after processing the string
- C) When a closing bracket does not match the stack top
- D) When the string length is odd

---

**6.** A Min Stack must support `get_min()` in O(1). A common approach is:

- A) Scan the entire stack on each `get_min` call
- B) Sort the stack after every push
- C) Maintain a parallel stack (or store min-with-value) tracking current minimums
- D) Use a queue instead of a stack

---

**7.** In a queue implemented with two stacks (`in_stack` and `out_stack`), when does transfer happen?

- A) On every enqueue
- B) When `out_stack` is empty and a dequeue or front is needed
- C) When `in_stack` is empty
- D) Never — transfer is not required

---

**8.** Which traversal does a queue naturally support?

- A) Depth-First Search (DFS)
- B) Breadth-First Search (BFS)
- C) In-order binary tree traversal
- D) Topological sort alone

---

**9.** In a circular queue of capacity `k` with a `size` counter, the rear index for enqueue is:

- A) Always `k - 1`
- B) `(front + size) % k` before incrementing size
- C) `(front - 1) % k`
- D) `size` without modulo

---

**10.** A monotonic decreasing stack is most useful for:

- A) Sorting a queue in O(1)
- B) Finding the next greater or smaller element for each position
- C) Implementing a min heap
- D) Reversing a linked list without pointers

---

## Answers

1. **B** — Stack = LIFO.
2. **B** — `append` and `pop()` from the end are amortized O(1).
3. **C** — Shifting all elements makes `pop(0)` O(n).
4. **C** — `deque` offers O(1) `append` and `popleft`.
5. **C** — Mismatched closing bracket means invalid string.
6. **C** — Track running minimums in auxiliary structure.
7. **B** — Lazy transfer preserves amortized O(1).
8. **B** — BFS processes nodes in FIFO discovery order.
9. **B** — Rear is computed relative to front and current size.
10. **B** — Monotonic stacks solve next-greater/smaller patterns.
