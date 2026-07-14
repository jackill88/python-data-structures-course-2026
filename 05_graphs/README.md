# Module 05 — Graphs

Learn how to model relationships, traverse networks, detect structure, and solve classic connectivity and path problems.

## Learning Objectives

By the end of this module you should be able to:

- Define graphs, trees, DAGs, and bipartite graphs precisely
- Choose between adjacency list, matrix, and edge-list representations
- Implement and use the shared `Graph` class for directed and undirected graphs
- State time/space complexity of BFS, DFS, and common graph operations
- Detect cycles, check bipartiteness, and verify tree structure
- Implement BFS and DFS traversals and apply them to path and connectivity problems

## Theory Lessons

| # | Topic | File |
|---|-------|------|
| 1 | What Is a Graph | [theory/01_what_is_a_graph.md](theory/01_what_is_a_graph.md) |
| 2 | Types of Graphs | [theory/02_types_of_graphs.md](theory/02_types_of_graphs.md) |
| 3 | Representation of Graphs | [theory/03_representation_of_graphs.md](theory/03_representation_of_graphs.md) |
| 4 | Graph Implementation | [theory/04_graph_implementation.md](theory/04_graph_implementation.md) |
| 5 | Complexities of Graph Operations | [theory/05_complexities_of_graph_operations.md](theory/05_complexities_of_graph_operations.md) |
| 6 | What Is a Bipartite Graph | [theory/06_what_is_a_bipartite_graph.md](theory/06_what_is_a_bipartite_graph.md) |
| 7 | Graph Traversal Algorithms | [theory/07_graph_traversal_algorithms.md](theory/07_graph_traversal_algorithms.md) |
| 8 | Quiz | [theory/08_graphs_quiz.md](theory/08_graphs_quiz.md) |

## Coding Challenges

Run all module tests:

```bash
pytest tests/05_graphs/ -v
```

| Challenge | File |
|-----------|------|
| Breadth First Search | [challenges/breadth_first_search.py](challenges/breadth_first_search.py) |
| Depth First Search | [challenges/depth_first_search.py](challenges/depth_first_search.py) |
| Path Exists | [challenges/path_exists.py](challenges/path_exists.py) |
| Shortest Path | [challenges/shortest_path.py](challenges/shortest_path.py) |
| Detect Cycle (Directed) | [challenges/detect_cycle_directed.py](challenges/detect_cycle_directed.py) |
| Graph Valid Tree | [challenges/graph_valid_tree.py](challenges/graph_valid_tree.py) |
| Count Edges (Undirected) | [challenges/count_edges_undirected.py](challenges/count_edges_undirected.py) |
| Remove Edge (Directed) | [challenges/remove_edge_directed.py](challenges/remove_edge_directed.py) |
| Mother Vertex | [challenges/mother_vertex.py](challenges/mother_vertex.py) |

## Suggested Study Path

1. Read theory lessons 1–7 in order.
2. Take the quiz and review missed topics.
3. Implement **BFS** and **DFS**, then tackle **Path Exists**, **Detect Cycle**, and **Graph Valid Tree**.
