from __future__ import annotations

from collections import defaultdict
from typing import DefaultDict, Dict, Hashable, Iterable, List, Optional, Set


class Graph:
    """Adjacency-list graph supporting directed and undirected edges."""

    def __init__(self, directed: bool = True):
        self.directed = directed
        self.adj: DefaultDict[Hashable, List[Hashable]] = defaultdict(list)

    def add_vertex(self, vertex: Hashable) -> None:
        _ = self.adj[vertex]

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

    def edges(self) -> List[tuple[Hashable, Hashable]]:
        result: List[tuple[Hashable, Hashable]] = []
        seen: Set[tuple[Hashable, Hashable]] = set()
        for u, neighbors in self.adj.items():
            for v in neighbors:
                edge = (u, v)
                if self.directed:
                    result.append(edge)
                else:
                    normalized = tuple(sorted((u, v), key=str))
                    if normalized not in seen:
                        seen.add(normalized)
                        result.append(edge)
        return result

    @classmethod
    def from_edges(
        cls,
        edges: Iterable[tuple[Hashable, Hashable]],
        directed: bool = True,
    ) -> Graph:
        graph = cls(directed=directed)
        for u, v in edges:
            graph.add_edge(u, v)
        return graph

    def to_dict(self) -> Dict[Hashable, List[Hashable]]:
        return {k: list(v) for k, v in self.adj.items()}
