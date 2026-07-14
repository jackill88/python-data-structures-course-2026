# Types of Graphs

Graphs are classified by edge direction, weights, connectivity, and special structure. Knowing the type tells you which algorithms apply.

## Directed vs Undirected

**Undirected** — edges have no direction; `(A, B)` means A↔B.

```python
undirected: dict[str, list[str]] = {
    "A": ["B", "C"],
    "B": ["A"],
    "C": ["A"],
}
# Edge A—B is stored twice (or normalized when counting)
```

**Directed (digraph)** — edges go one way; `(A, B)` means A→B only.

```python
directed: dict[str, list[str]] = {
    "A": ["B"],
    "B": ["C"],
    "C": [],
}
```

## Weighted vs Unweighted

**Unweighted** — all edges equal; count hops for shortest path.

**Weighted** — each edge has a cost/distance.

```python
weighted: dict[str, list[tuple[str, int]]] = {
    "A": [("B", 4), ("C", 2)],
    "B": [("D", 5)],
    "C": [("B", 1), ("D", 8)],
    "D": [],
}
```

Use **Dijkstra** or **Bellman-Ford** for weighted shortest paths; **BFS** for unweighted.

## Cyclic vs Acyclic

- **Acyclic** — no cycles. A directed acyclic graph (**DAG**) supports topological sort.
- **Cyclic** — contains at least one cycle. Cycle detection is a top interview topic.

## Connectedness

| Type | Definition |
|------|------------|
| Connected (undirected) | Every vertex reachable from every other |
| Disconnected | Multiple connected components |
| Strongly connected (directed) | Mutual reachability for all pairs |
| Weakly connected (directed) | Connected if directions ignored |

## Special Graph Families

### Complete Graph
Every pair of distinct vertices has an edge. **K_n** has **n(n−1)/2** undirected edges.

### Bipartite Graph
Vertices split into two sets; every edge crosses sets (no edge within a set). Testable via 2-coloring BFS/DFS.

### Tree
Connected + acyclic. Exactly **|V| − 1** edges.

### Forest
Collection of trees (acyclic, possibly disconnected).

## Density

- **Sparse** — few edges relative to V²; adjacency list preferred
- **Dense** — many edges; adjacency matrix can be practical

## Interview Cheat Sheet

| Problem signal | Likely graph type |
|----------------|-------------------|
| Prerequisites, course schedule | Directed, acyclic (DAG) |
| Mutual friendships | Undirected |
| Road distance / cost | Weighted |
| One-way streets | Directed |
| Valid tree? | Undirected, acyclic, \|E\| = \|V\| − 1 |
| Team split / conflict | Bipartite |

## Counting Edges — Undirected

```python
def count_edges_undirected(adj: dict[str, list[str]]) -> int:
    total = sum(len(neighbors) for neighbors in adj.values())
    return total // 2  # each edge counted twice
```

For a **tree** with `n` vertices, expect exactly `n - 1` edges.
