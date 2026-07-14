# Module 09 — Hashing

Master hash tables for O(1) average lookups — the workhorse behind two-sum, frequency counting, deduplication, and countless interview shortcuts.

## Learning Objectives

By the end of this module you should be able to:

- Explain how hash tables achieve average O(1) insert, search, and delete
- Design and evaluate hash functions and understand collision handling
- Implement a hash table from scratch with chaining
- Compare trees and hash tables for search, ordering, and memory trade-offs
- Choose between Python `dict` and `set` for interview problems
- Apply hashing to complement checks, prefix sums, and multiset problems

## Theory Lessons

| # | Topic | File |
|---|-------|------|
| 1 | What Is a Hash Table | [theory/01_what_is_a_hash_table.md](theory/01_what_is_a_hash_table.md) |
| 2 | Hash Function | [theory/02_hash_function.md](theory/02_hash_function.md) |
| 3 | Collisions | [theory/03_collisions.md](theory/03_collisions.md) |
| 4 | Building a Hash Table from Scratch | [theory/04_building_hash_table_from_scratch.md](theory/04_building_hash_table_from_scratch.md) |
| 5 | Add / Remove / Search Implementation | [theory/05_hash_table_operations.md](theory/05_hash_table_operations.md) |
| 6 | Hash Table Overview | [theory/06_hash_table_overview.md](theory/06_hash_table_overview.md) |
| 7 | Trees vs Hash Table | [theory/07_trees_vs_hash_table.md](theory/07_trees_vs_hash_table.md) |
| 8 | Dictionary vs Set | [theory/08_dictionary_vs_set.md](theory/08_dictionary_vs_set.md) |
| 9 | Quiz | [theory/09_hashing_quiz.md](theory/09_hashing_quiz.md) |

## Coding Challenges

Run all module tests:

```bash
pytest tests/09_hashing/ -v
```

| Challenge | File |
|-----------|------|
| List Subset | [challenges/list_subset.py](challenges/list_subset.py) |
| Lists Disjoint | [challenges/lists_disjoint.py](challenges/lists_disjoint.py) |
| Symmetric Pairs | [challenges/symmetric_pairs.py](challenges/symmetric_pairs.py) |
| Trace Journey | [challenges/trace_journey.py](challenges/trace_journey.py) |
| Two Pairs Equal Sum | [challenges/two_pairs_equal_sum.py](challenges/two_pairs_equal_sum.py) |
| Sublist Sum Zero | [challenges/sublist_sum_zero.py](challenges/sublist_sum_zero.py) |
| Word Formation Hash | [challenges/word_formation_hash.py](challenges/word_formation_hash.py) |
| Two Sum Hash | [challenges/two_sum_hash.py](challenges/two_sum_hash.py) |
| First Non Repeating Hash | [challenges/first_non_repeating_hash.py](challenges/first_non_repeating_hash.py) |
| Linked List Cycle Hash | [challenges/linked_list_cycle_hash.py](challenges/linked_list_cycle_hash.py) |
| Remove Duplicates Hash | [challenges/remove_duplicates_hash.py](challenges/remove_duplicates_hash.py) |
| Union Intersection Hash | [challenges/union_intersection_hash.py](challenges/union_intersection_hash.py) |

## Suggested Study Path

1. Read theory lessons 1–8 in order.
2. Take the quiz and review any missed concepts.
3. Start with **Two Sum Hash** and **First Non Repeating Hash**, then progress through subset/disjoint problems before tackling **Sublist Sum Zero** and **Trace Journey**.
