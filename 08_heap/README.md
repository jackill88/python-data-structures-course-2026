# Module 08 — Heap

Learn priority queues and heap-ordered arrays — essential for top-K problems, scheduling, merge patterns, and efficient median tracking.

## Learning Objectives

By the end of this module you should be able to:

- Explain heap properties and the array representation of a complete binary tree
- Distinguish max-heaps from min-heaps and state when each applies
- Implement heapify, insert, extract, and build-heap operations
- Analyze O(log n) insert/extract and O(n) build-heap complexity
- Use Python's `heapq` module confidently in interviews
- Solve top-K, k-th element, and heap-conversion interview problems

## Theory Lessons

| # | Topic | File |
|---|-------|------|
| 1 | What Is a Heap | [theory/01_what_is_a_heap.md](theory/01_what_is_a_heap.md) |
| 2 | Max Heap — Introduction & Implementation | [theory/02_max_heap.md](theory/02_max_heap.md) |
| 3 | Min Heap — Introduction & Implementation | [theory/03_min_heap.md](theory/03_min_heap.md) |
| 4 | Quiz | [theory/04_heap_quiz.md](theory/04_heap_quiz.md) |

## Coding Challenges

Run all module tests:

```bash
pytest tests/08_heap/ -v
```

| Challenge | File |
|-----------|------|
| Max Heap to Min Heap | [challenges/max_heap_to_min_heap.py](challenges/max_heap_to_min_heap.py) |
| K Smallest | [challenges/k_smallest.py](challenges/k_smallest.py) |
| K Largest | [challenges/k_largest.py](challenges/k_largest.py) |

## Suggested Study Path

1. Read theory lessons 1–3 in order.
2. Take the quiz and review any missed concepts.
3. Start with **K Smallest** and **K Largest** using `heapq`, then tackle **Max Heap to Min Heap**.
