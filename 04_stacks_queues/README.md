# Module 04 — Stacks & Queues

Master LIFO and FIFO structures — the backbone of bracket matching, undo systems, BFS, and countless interview patterns.

## Learning Objectives

By the end of this module you should be able to:

- Explain stack (LIFO) and queue (FIFO) semantics and when to use each
- Implement stacks and queues using lists, deques, linked lists, and two-stack patterns
- Analyze time and space complexity of core operations
- Apply stacks to parsing, monotonic-stack, and min-stack problems
- Apply queues to BFS, level-order processing, and circular-buffer designs
- Recognize classic patterns: valid parentheses, next greater element, queue-from-stacks

## Theory Lessons

| # | Topic | File |
|---|-------|------|
| 1 | What Is a Stack | [theory/01_what_is_a_stack.md](theory/01_what_is_a_stack.md) |
| 2 | Stack Implementation | [theory/02_stack_implementation.md](theory/02_stack_implementation.md) |
| 3 | What Is a Queue | [theory/03_what_is_a_queue.md](theory/03_what_is_a_queue.md) |
| 4 | Queue Implementation | [theory/04_queue_implementation.md](theory/04_queue_implementation.md) |
| 5 | Quiz | [theory/05_stacks_queues_quiz.md](theory/05_stacks_queues_quiz.md) |

## Coding Challenges

Run all module tests:

```bash
pytest tests/04_stacks_queues/ -v
```

| Challenge | File |
|-----------|------|
| Valid Parentheses | [challenges/valid_parentheses.py](challenges/valid_parentheses.py) |
| Evaluate Postfix Expression | [challenges/evaluate_postfix.py](challenges/evaluate_postfix.py) |
| Min Stack | [challenges/min_stack.py](challenges/min_stack.py) |
| Next Greater Element | [challenges/next_greater_element.py](challenges/next_greater_element.py) |
| Sort a Stack | [challenges/sort_stack.py](challenges/sort_stack.py) |
| Two Stacks in One List | [challenges/two_stacks_one_list.py](challenges/two_stacks_one_list.py) |
| Queue Using Stacks | [challenges/queue_using_stacks.py](challenges/queue_using_stacks.py) |
| Reverse First K Elements of Queue | [challenges/reverse_first_k_queue.py](challenges/reverse_first_k_queue.py) |
| Generate Binary Numbers | [challenges/binary_numbers_queue.py](challenges/binary_numbers_queue.py) |
| Find Celebrity | [challenges/find_celebrity.py](challenges/find_celebrity.py) |

## Suggested Study Path

1. Read theory lessons 1–4 in order.
2. Take the quiz and review any missed concepts.
3. Start with **Valid Parentheses** and **Queue Using Stacks**, then progress to **Min Stack** and **Next Greater Element**.
