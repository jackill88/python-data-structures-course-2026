# What Is a Graph?

A **graph** is a collection of **vertices** (nodes) connected by **edges** (links). Unlike trees, graphs may contain **cycles** and are not required to have a single root or hierarchical structure.

Formally: **G = (V, E)** where V is the set of vertices and E is the set of edges.

## Why Graphs Appear Everywhere

| Domain | Graph models |
|--------|--------------|
| Maps / GPS | Intersections = vertices, roads = weighted edges |
| Social networks | People = vertices, friendships = edges |
| Dependencies | Tasks/packages = vertices, prerequisites = directed edges |
| Web | Pages = vertices, hyperlinks = directed edges |
| Circuit design | Components = vertices, wires = edges |

## Basic Terminology

- **Adjacent** — two vertices connected by an edge
- **Degree** — number of edges incident to a vertex (in directed graphs: in-degree + out-degree)
- **Path** — sequence of vertices where consecutive pairs share an edge
- **Cycle** — path that starts and ends at the same vertex
- **Connected** (undirected) — path exists between every pair of vertices
- **Strongly connected** (directed) — directed path exists both ways between every pair

## Simple Python Representation

```python
# Adjacency list for an undirected graph
graph: dict[str, list[str]] = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B"],
}

def neighbors(vertex: str) -> list[str]:
    return graph.get(vertex, [])
```

## Graph vs Tree

| Property | Tree | General Graph |
|----------|------|---------------|
| Cycles | No | May have cycles |
| Root | Single root (usually) | No root required |
| Edge count | Exactly V − 1 (connected) | No fixed formula |
| Parent/child | Well-defined | Not necessarily |

A **tree is a connected acyclic graph**. Many interview problems ask whether a graph is a valid tree.

## Interview Mindset

When you see a problem involving **relationships**, **paths**, **connectivity**, or **dependencies**, sketch a graph:

1. What are the vertices?
2. Are edges directed or undirected?
3. Are edges weighted?
4. What is the question — reachability, shortest path, cycle, ordering?

## Quick Example — Path Exists

```python
def has_path(adj: dict[str, list[str]], start: str, target: str) -> bool:
    if start == target:
        return True
    visited = {start}
    stack = [start]

    while stack:
        node = stack.pop()
        for neighbor in adj.get(node, []):
            if neighbor == target:
                return True
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    return False
```

This is DFS — covered in depth in the traversal lesson.
