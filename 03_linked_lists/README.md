# Module 03: Linked Lists

Understand linked lists from the ground up — singly and doubly linked — and when they beat or lose to Python lists in interviews.

## Learning Objectives

By the end of this module you will be able to:

- Implement and traverse singly linked lists using `ListNode`
- Compare linked lists to arrays/lists on access, insertion, and memory
- Perform search, length, insert, and delete operations on linked lists
- Implement insertion at head, tail, and middle positions
- Delete nodes by value or by position while handling edge cases
- Explain doubly linked lists and trade-offs vs singly linked lists
- Solve classic problems: reverse, cycle detection, find middle, nth from end

## Lessons

| # | Topic | Theory |
|---|-------|--------|
| 1 | Singly Linked Lists | [theory/01_singly_linked_lists.md](theory/01_singly_linked_lists.md) |
| 2 | Linked Lists vs Lists | [theory/02_linked_lists_vs_lists.md](theory/02_linked_lists_vs_lists.md) |
| 3 | Basic Linked List Operations | [theory/03_basic_linked_list_operations.md](theory/03_basic_linked_list_operations.md) |
| 4 | Singly Linked List Insertion | [theory/04_singly_linked_list_insertion.md](theory/04_singly_linked_list_insertion.md) |
| 5 | Singly Linked List Deletion | [theory/05_singly_linked_list_deletion.md](theory/05_singly_linked_list_deletion.md) |
| 6 | Doubly Linked Lists | [theory/06_doubly_linked_lists.md](theory/06_doubly_linked_lists.md) |
| 7 | Singly vs Doubly Linked Lists | [theory/07_singly_vs_doubly_linked_lists.md](theory/07_singly_vs_doubly_linked_lists.md) |

## Quiz

Test your understanding: [quizzes/linked_lists_quiz.md](quizzes/linked_lists_quiz.md)

## Challenges

| Challenge | File |
|-----------|------|
| Length of Linked List | [challenges/length_of_linked_list.py](challenges/length_of_linked_list.py) |
| Search in Singly Linked List | [challenges/search_sll.py](challenges/search_sll.py) |
| Insertion at Tail | [challenges/insertion_at_tail.py](challenges/insertion_at_tail.py) |
| Deletion by Value | [challenges/deletion_by_value.py](challenges/deletion_by_value.py) |
| Reverse Linked List | [challenges/reverse_linked_list.py](challenges/reverse_linked_list.py) |
| Middle of Linked List | [challenges/middle_of_linked_list.py](challenges/middle_of_linked_list.py) |
| Nth Node from End | [challenges/nth_from_end.py](challenges/nth_from_end.py) |
| Linked List Cycle | [challenges/linked_list_cycle.py](challenges/linked_list_cycle.py) |
| Remove Duplicates | [challenges/remove_duplicates.py](challenges/remove_duplicates.py) |
| Union and Intersection | [challenges/union_intersection.py](challenges/union_intersection.py) |
| DLL Palindrome | [challenges/dll_palindrome.py](challenges/dll_palindrome.py) |

Run tests for this module:

```bash
pytest tests/03_linked_lists/ -v
```

This module uses `ListNode` and `DoublyListNode` from `shared/linked_list.py`.
