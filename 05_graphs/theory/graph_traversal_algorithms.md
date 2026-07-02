# Graph Traversal Algorithms

**Traversal** visits every reachable vertex systematically. The two foundational algorithms are **Depth-First Search (DFS)** and **Breadth-First Search (BFS)**. Both run in **O(V + E)** on adjacency lists.

## DFS — Depth-First Search

Explore as deep as possible before backtracking. Uses a **stack** (explicit or recursion).

### Recursive DFS

```python
from typing import Hashable, List
from shared.graph import Graph


def dfs_recursive(graph: Graph, start: Hashable) -> List[Hashable]:
    visited: set[Hashable] = set()
    order: List[Hashable] = []

    def explore(node: Hashable) -> None:
        visited.add(node)
        order.append(node)
        for neighbor in graph.adj[node]:
            if neighbor not in visited:
                explore(neighbor)

    explore(start)
    return order
```

### Iterative DFS

```python
def dfs_iterative(graph: Graph, start: Hashable) -> List[Hashable]:
    visited: set[Hashable] = set()
    order: List[Hashable] = []
    stack = [start]

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Push neighbors in reverse for same order as recursive (optional)
        for neighbor in reversed(graph.adj[node]):
            if neighbor not in visited:
                stack.append(neighbor)
    return order
```

### When to Use DFS

- Detect cycles (directed and undirected)
- Topological sort (on DAGs)
- Path existence / enumerate paths
- Connected components
- Flood fill on grids (implicit graphs)

## BFS — Breadth-First Search

Explore neighbors level by level. Uses a **queue**.

```python
from collections import deque
from typing import Hashable, List
from shared.graph import Graph


def bfs(graph: Graph, start: Hashable) -> List[Hashable]:
    visited: set[Hashable] = {start}
    order: List[Hashable] = []
    queue: deque[Hashable] = deque([start])

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.adj[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order
```

### When to Use BFS

- **Shortest path in unweighted graphs** (fewest edges)
- Level-order / distance from source
- Bipartite checking (2-color by level)
- Spreading processes (infection, fire)

## BFS Shortest Path (Unweighted)

```python
def shortest_path_unweighted(
    adj: dict[str, list[str]], start: str, target: str
) -> list[str] | None:
    if start == target:
        return [start]

    visited = {start}
    queue: deque[tuple[str, list[str]]] = deque([(start, [start])])

    while queue:
        node, path = queue.popleft()
        for neighbor in adj.get(node, []):
            if neighbor in visited:
                continue
            new_path = path + [neighbor]
            if neighbor == target:
                return new_path
            visited.add(neighbor)
            queue.append((neighbor, new_path))
    return None
```

For path reconstruction at scale, store `parent[node]` instead of full path copies.

## Cycle Detection

### Undirected — DFS with parent

```python
def has_cycle_undirected(adj: dict[int, list[int]]) -> bool:
    visited: set[int] = set()

    def dfs(node: int, parent: int | None) -> bool:
        visited.add(node)
        for neighbor in adj[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    for node in adj:
        if node not in visited and dfs(node, None):
            return True
    return False
```

### Directed — three-color DFS

```python
def has_cycle_directed(adj: dict[int, list[int]]) -> bool:
    WHITE, GRAY, BLACK = 0, 1, 2
    state = {node: WHITE for node in adj}

    def dfs(node: int) -> bool:
        state[node] = GRAY
        for neighbor in adj[node]:
            if state[neighbor] == GRAY:
                return True
            if state[neighbor] == WHITE and dfs(neighbor):
                return True
        state[node] = BLACK
        return False

    return any(state[n] == WHITE and dfs(n) for n in adj)
```

**Gray** = in current recursion stack (back edge → cycle).

## Topological Sort (DAG)

### Kahn's Algorithm (BFS by in-degree)

```python
from collections import deque


def topological_sort(adj: dict[int, list[int]], n: int) -> list[int] | None:
    in_degree = [0] * n
    for u in adj:
        for v in adj[u]:
            in_degree[v] += 1

    queue: deque[int] = deque(i for i in range(n) if in_degree[i] == 0)
    order: list[int] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in adj.get(node, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == n else None  # None if cycle exists
```

## DFS vs BFS Summary

| | DFS | BFS |
|---|-----|-----|
| Data structure | Stack / recursion | Queue |
| Shortest path (unweighted) | No guarantee | Yes |
| Memory on deep graphs | O(V) stack depth | O(V) queue width |
| Topological sort | Natural (post-order) | Kahn's algorithm |
| Grid intuition | Drill deep first | Expand ring by ring |

## Interview Template

```python
visited = set()
for each node in all_vertices:      # handle disconnected graphs
    if node not in visited:
        bfs_or_dfs_from(node)
```

Always account for **disconnected components** unless the problem guarantees one component.
