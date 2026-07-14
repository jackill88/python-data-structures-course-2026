# Complexities of Graph Operations

Big-O for graph operations depends on representation (**V** = vertices, **E** = edges) and whether the graph is sparse or dense.

## Core Operations — Adjacency List

| Operation | Time | Space |
|-----------|------|-------|
| Create empty graph | O(1) | O(1) |
| Add vertex | O(1) | O(1) |
| Add edge | O(1) | O(1) |
| Remove edge | O(deg(u)) | O(1) |
| Check if edge (u, v) exists | O(deg(u)) | O(1) |
| List all neighbors of u | O(deg(u)) | O(1) extra |
| List all vertices | O(V + E) | O(V) output |
| List all edges | O(V + E) | O(E) output |
| Total storage | — | O(V + E) |

**deg(u)** = degree of vertex u (out-degree in directed graphs).

## Core Operations — Adjacency Matrix

| Operation | Time | Space |
|-----------|------|-------|
| Add / remove edge | O(1) | O(1) |
| Check edge exists | O(1) | O(1) |
| List neighbors of u | O(V) | O(1) extra |
| Total storage | — | O(V²) |

## Traversal Algorithms

| Algorithm | Time | Space (auxiliary) | Use case |
|-----------|------|-------------------|----------|
| BFS | O(V + E) | O(V) queue + visited | shortest path (unweighted), levels |
| DFS (recursive/iterative) | O(V + E) | O(V) stack/recursion | connectivity, cycles, paths |
| Topological sort (DFS/Kahn) | O(V + E) | O(V) | DAG ordering |
| Dijkstra (binary heap) | O((V + E) log V) | O(V) | shortest path, non-negative weights |
| Bellman-Ford | O(V · E) | O(V) | negative weights allowed |
| Floyd-Warshall | O(V³) | O(V²) | all-pairs shortest paths |
| Union-Find (Kruskal) | O(E α(V)) | O(V) | MST, connectivity |

## Connectivity & Structure

| Problem | Typical approach | Time |
|---------|------------------|------|
| Connected components (undirected) | BFS/DFS | O(V + E) |
| Strongly connected components | Kosaraju / Tarjan | O(V + E) |
| Cycle in undirected graph | DFS with parent | O(V + E) |
| Cycle in directed graph | DFS 3-color / Kahn | O(V + E) |
| Bipartite check | BFS 2-coloring | O(V + E) |
| Is valid tree? | \|E\| = \|V\| − 1 + connected | O(V + E) |

## Path Problems

| Problem | Unweighted | Weighted (non-negative) |
|---------|------------|-------------------------|
| Single-source shortest path | BFS — O(V + E) | Dijkstra — O((V+E) log V) |
| All-pairs shortest path | V × BFS — O(V·(V+E)) | Floyd-Warshall — O(V³) |
| Path existence | BFS/DFS — O(V + E) | same with appropriate algorithm |

## Space Complexity Notes

- **Visited set:** O(V)
- **BFS queue:** O(V) worst case (e.g., complete graph level)
- **DFS recursion stack:** O(V) worst case (long path / skewed graph)
- **Adjacency list input itself:** O(V + E) — usually not counted as auxiliary

## Dense vs Sparse — When It Matters

```
Sparse: E ≈ O(V)     → adjacency list wins
Dense:  E ≈ O(V²)    → matrix may be competitive
```

For **V = 10⁶** and **E = 10⁶**, a matrix needs 10¹² cells — impossible. Adjacency list is mandatory.

## Interview Pattern

When stating complexity, say:

> "We visit each vertex once and each edge once, so **O(V + E)** time and **O(V)** extra space for the visited set and queue/stack."

This phrase applies to BFS, DFS, and most linear graph traversals.
