# Representation of Graphs

How you store a graph affects time complexity of neighbor lookup, edge insertion, and memory use. Know two representations cold: **adjacency list** and **adjacency matrix**.

## 1. Adjacency List

Each vertex maps to a list of neighbors.

```python
# Directed graph
adj_list: dict[int, list[int]] = {
    0: [1, 2],
    1: [2],
    2: [3],
    3: [],
}
```

| Operation | Time | Notes |
|-----------|------|-------|
| Add vertex | O(1) | Create empty list |
| Add edge u→v | O(1) | Append v to adj[u] |
| Check edge u→v | O(deg(u)) | Scan u's list |
| Iterate neighbors of u | O(deg(u)) | Direct list access |
| Space | O(V + E) | Preferred for sparse graphs |

**Best for:** most interview and real-world graphs (sparse).

## 2. Adjacency Matrix

`V × V` boolean or numeric table. `matrix[u][v] = 1` (or weight) if edge exists.

```python
# 4 vertices, directed
matrix = [
    [0, 1, 1, 0],  # 0 → 1, 2
    [0, 0, 1, 0],  # 1 → 2
    [0, 0, 0, 1],  # 2 → 3
    [0, 0, 0, 0],
]

def has_edge(u: int, v: int) -> bool:
    return matrix[u][v] != 0
```

| Operation | Time | Notes |
|-----------|------|-------|
| Add edge | O(1) | Set matrix[u][v] |
| Check edge | O(1) | Direct index |
| Iterate neighbors | O(V) | Scan full row |
| Space | O(V²) | Heavy for large sparse graphs |

**Best for:** dense graphs, fast edge-existence queries, Floyd-Warshall.

## 3. Edge List

List of `(u, v)` or `(u, v, weight)` tuples.

```python
edges: list[tuple[int, int]] = [(0, 1), (0, 2), (1, 2), (2, 3)]
```

Compact storage; neighbor queries require scanning. Used in **Kruskal's MST** (sort edges).

## Comparison Table

| Criterion | Adjacency List | Adjacency Matrix | Edge List |
|-----------|----------------|------------------|-----------|
| Space | O(V + E) | O(V²) | O(E) |
| Edge lookup | O(deg) | O(1) | O(E) |
| Add edge | O(1) | O(1) | O(1) |
| Iterate neighbors | O(deg) | O(V) | O(E) |
| Typical use | BFS, DFS, Dijkstra | dense / transitive closure | Kruskal |

## Weighted Graph Representations

**List of tuples:**
```python
adj: dict[str, list[tuple[str, int]]] = {
    "A": [("B", 5), ("C", 3)],
    "B": [("C", 1)],
    "C": [],
}
```

**Matrix with ∞ for missing edges:**
```python
INF = float("inf")
w = [
    [0, 5, 3],
    [INF, 0, 1],
    [INF, INF, 0],
]
```

## Converting Representations

```python
def edge_list_to_adj_list(
    edges: list[tuple[int, int]], num_vertices: int, directed: bool = True
) -> dict[int, list[int]]:
    adj: dict[int, list[int]] = {i: [] for i in range(num_vertices)}
    for u, v in edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    return adj
```

## Interview Recommendation

Default to **adjacency list** (`dict` + `list` or `defaultdict(list)`). Mention matrix when the interviewer asks about dense graphs or O(1) edge lookup.

This course's `shared.graph.Graph` class uses an adjacency list — the representation you'll use in coding challenges.
