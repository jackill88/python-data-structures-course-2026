# Graph Implementation

This module uses the shared `Graph` class from `shared.graph`. Understanding its design prepares you for BFS, DFS, cycle detection, and path problems.

## Shared Graph Class

```python
from shared.graph import Graph

# Directed graph (default)
g = Graph(directed=True)
g.add_edge("A", "B")
g.add_edge("B", "C")

print(g.vertices())       # {'A', 'B', 'C'}
print(g.to_dict())        # adjacency list view
```

### Building from Edges

```python
edges = [("A", "B"), ("A", "C"), ("B", "D")]
g = Graph.from_edges(edges, directed=True)
```

### Undirected Graph

```python
g = Graph(directed=False)
g.add_edge(1, 2)  # adds 1→2 and 2→1
```

## Full Adjacency-List Implementation

```python
from collections import defaultdict
from typing import DefaultDict, Hashable, List, Set


class Graph:
    def __init__(self, directed: bool = True) -> None:
        self.directed = directed
        self.adj: DefaultDict[Hashable, List[Hashable]] = defaultdict(list)

    def add_vertex(self, vertex: Hashable) -> None:
        _ = self.adj[vertex]  # ensure key exists

    def add_edge(self, u: Hashable, v: Hashable) -> None:
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    def remove_edge(self, u: Hashable, v: Hashable) -> bool:
        removed = False
        if v in self.adj[u]:
            self.adj[u].remove(v)
            removed = True
        if not self.directed and u in self.adj[v]:
            self.adj[v].remove(u)
            removed = True
        return removed

    def vertices(self) -> Set[Hashable]:
        verts: Set[Hashable] = set(self.adj.keys())
        for neighbors in self.adj.values():
            verts.update(neighbors)
        return verts
```

## Design Decisions

### `defaultdict(list)`
New vertices appear automatically when you add edges — no separate vertex registry needed.

### Directed vs Undirected Flag
Single `add_edge` method handles both modes; undirected edges are stored in both directions.

### Remove Edge — O(deg)
`list.remove` scans the neighbor list. For frequent deletions, use a `set` per vertex (loses order) or adjacency matrix.

## Adjacency Matrix Implementation (Compact)

```python
class MatrixGraph:
    def __init__(self, n: int, directed: bool = True) -> None:
        self.n = n
        self.directed = directed
        self.matrix = [[0] * n for _ in range(n)]

    def add_edge(self, u: int, v: int, weight: int = 1) -> None:
        self.matrix[u][v] = weight
        if not self.directed:
            self.matrix[v][u] = weight

    def has_edge(self, u: int, v: int) -> bool:
        return self.matrix[u][v] != 0

    def neighbors(self, u: int) -> list[int]:
        return [v for v in range(self.n) if self.matrix[u][v] != 0]
```

## Weighted Extension

```python
from typing import DefaultDict, Hashable, List, Tuple

WeightedAdj = DefaultDict[Hashable, List[Tuple[Hashable, int]]]

def add_weighted_edge(adj: WeightedAdj, u: Hashable, v: Hashable, w: int) -> None:
    adj[u].append((v, w))
```

## Testing Your Implementation

```python
def test_undirected_edge_count() -> None:
    g = Graph(directed=False)
    for u, v in [(1, 2), (2, 3), (3, 1)]:
        g.add_edge(u, v)
    assert len(g.edges()) == 3
    assert g.vertices() == {1, 2, 3}
```

## Interview Tips

1. Clarify **directed vs undirected** before coding.
2. Ask if **multi-edges** or **self-loops** are allowed.
3. For large sparse graphs, always prefer **adjacency list**.
4. When vertices are `0..n-1`, a `list[list[int]]` is faster than a hash map.
