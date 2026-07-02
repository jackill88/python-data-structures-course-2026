# What Is a Bipartite Graph?

A graph is **bipartite** if its vertices can be divided into two disjoint sets **U** and **V** such that **every edge connects a vertex in U to one in V** — no edge connects two vertices within the same set.

Equivalently: a graph is bipartite **if and only if it contains no odd-length cycle**.

## Visual Intuition

```
Set U:  {0, 2, 4}          Set V:  {1, 3, 5}

    0 -------- 1
    |          |
    2 -------- 3
    |          |
    4 -------- 5

Every edge crosses between sets.
```

A triangle (3-cycle) is **not** bipartite — you cannot 2-color it.

## Two-Coloring Test

Assign colors 0 and 1 alternately. If a neighbor ever shares the same color, the graph is not bipartite.

```python
from collections import deque
from typing import Hashable


def is_bipartite(adj: dict[Hashable, list[Hashable]]) -> bool:
    color: dict[Hashable, int] = {}

    for start in adj:
        if start in color:
            continue
        color[start] = 0
        queue: deque[Hashable] = deque([start])

        while queue:
            node = queue.popleft()
            for neighbor in adj[node]:
                if neighbor not in color:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False
    return True
```

**Time:** O(V + E) per component.  
**Space:** O(V).

## DFS Variant

```python
def is_bipartite_dfs(adj: dict[int, list[int]]) -> bool:
    color: dict[int, int] = {}

    def dfs(node: int, c: int) -> bool:
        color[node] = c
        for neighbor in adj.get(node, []):
            if neighbor not in color:
                if not dfs(neighbor, 1 - c):
                    return False
            elif color[neighbor] == c:
                return False
        return True

    for node in adj:
        if node not in color and not dfs(node, 0):
            return False
    return True
```

## Complete Bipartite Graph K_{m,n}

Every vertex in set A (size m) connects to every vertex in set B (size n).  
Edge count: **m × n**.

## Common Interview Problems

| Problem | Bipartite connection |
|---------|---------------------|
| Can teams be split with no internal conflicts? | Conflict graph must be bipartite |
| Graph coloring with 2 colors | Same as bipartite check |
| Matching problems | Bipartite graphs enable Hopcroft-Karp |
| "Divide into two groups" with pair constraints | Model as bipartite or detect odd cycle |

## Key Theorems (Good to Mention)

1. **No odd cycle** ⟺ bipartite (undirected graphs).
2. Every **tree** is bipartite (no cycles at all).
3. A **graph with an odd cycle** cannot be bipartite.

## Pitfalls

- **Disconnected graphs** — run coloring from every unvisited component.
- **Self-loops** — a self-loop makes a graph non-bipartite (vertex adjacent to itself).
- **Isolated vertices** — trivially bipartite; handle vertices with empty neighbor lists.

## Example — Not Bipartite

```python
triangle = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1],
}
print(is_bipartite(triangle))  # False — odd 3-cycle
```

## Example — Bipartite

```python
square = {
    0: [1, 3],
    1: [0, 2],
    2: [1, 3],
    3: [0, 2],
}
print(is_bipartite(square))  # True
```
