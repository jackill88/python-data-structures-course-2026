# Module 06 — Trees

From binary tree traversals to BST operations and self-balancing structures — the core of hierarchical interview problems.

## Learning Objectives

By the end of this module you should be able to:

- Define tree properties, terminology, and the relationship between trees and graphs
- Distinguish binary, complete, skewed, and balanced trees
- Implement BST search, insertion, and deletion
- Perform pre-order, in-order, post-order, and level-order traversals (recursive and iterative)
- Explain why self-balancing matters and compare AVL, Red-Black, and 2-3 / 2-3-4 trees
- Apply DFS/BFS patterns to path, ancestor, height, and distance problems on `TreeNode`

## Theory Lessons

| # | Topic | File |
|---|-------|------|
| 1 | Trees and Basic Properties | [theory/01_trees_and_basic_properties.md](theory/01_trees_and_basic_properties.md) |
| 2 | What Makes a Tree Balanced | [theory/02_what_makes_a_tree_balanced.md](theory/02_what_makes_a_tree_balanced.md) |
| 3 | Binary Tree | [theory/03_binary_tree.md](theory/03_binary_tree.md) |
| 4 | Complete Binary Trees | [theory/04_complete_binary_trees.md](theory/04_complete_binary_trees.md) |
| 5 | Skewed Binary Trees | [theory/05_skewed_binary_trees.md](theory/05_skewed_binary_trees.md) |
| 6 | Binary Search Tree (BST) | [theory/06_bst.md](theory/06_bst.md) |
| 7 | Implementing BST in Python | [theory/07_implementing_bst_in_python.md](theory/07_implementing_bst_in_python.md) |
| 8 | BST Insertion | [theory/08_bst_insertion.md](theory/08_bst_insertion.md) |
| 9 | BST Insertion Implementation | [theory/09_bst_insertion_implementation.md](theory/09_bst_insertion_implementation.md) |
| 10 | Searching in BST | [theory/10_searching_in_bst.md](theory/10_searching_in_bst.md) |
| 11 | BST Deletion | [theory/11_bst_deletion.md](theory/11_bst_deletion.md) |
| 12 | Pre/Post/In-Order Traversal | [theory/12_pre_post_in_order_traversal.md](theory/12_pre_post_in_order_traversal.md) |
| 13 | AVL Tree — Insertion & Deletion | [theory/13_avl_tree_insertion_deletion.md](theory/13_avl_tree_insertion_deletion.md) |
| 14 | Red-Black Tree — Insertion & Deletion | [theory/14_red_black_tree_insertion_deletion.md](theory/14_red_black_tree_insertion_deletion.md) |
| 15 | 2-3 Tree — Insertion & Deletion Cases | [theory/15_2_3_tree_insertion_deletion_cases.md](theory/15_2_3_tree_insertion_deletion_cases.md) |
| 16 | 2-3-4 Trees | [theory/16_2_3_4_trees.md](theory/16_2_3_4_trees.md) |
| 17 | Overview of Trees | [theory/17_overview_of_trees.md](theory/17_overview_of_trees.md) |
| 18 | Quiz | [theory/18_trees_quiz.md](theory/18_trees_quiz.md) |

## Coding Challenges

Run all module tests:

```bash
pytest tests/06_trees/ -v
```

| Challenge | File |
|-----------|------|
| BST Minimum | [challenges/bst_minimum.py](challenges/bst_minimum.py) |
| BST Kth Maximum | [challenges/bst_kth_maximum.py](challenges/bst_kth_maximum.py) |
| BST Height | [challenges/bst_height.py](challenges/bst_height.py) |
| BST Ancestors | [challenges/bst_ancestors.py](challenges/bst_ancestors.py) |
| Nodes at Distance K | [challenges/nodes_at_distance_k.py](challenges/nodes_at_distance_k.py) |

## Suggested Study Path

1. Read lessons 1–12 (properties through traversals).
2. Skim lessons 13–16 for balancing theory (high-value for system design interviews).
3. Take the quiz, then solve **BST Minimum** → **BST Height** → **BST Kth Maximum** → **Nodes at Distance K**.
