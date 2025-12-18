"""
Adjacency List graph representation.

Core idea:
Store a mapping: vertex -> list of neighbors.

Why it's useful:
- Space efficient for sparse graphs
- Fast neighbor iteration (only traverse actual edges)
"""

from __future__ import annotations
from typing import Dict, List


class GraphAdjList:
    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self.adj: Dict[int, List[int]] = {}

    def add_vertex(self, v: int) -> None:
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u: int, v: int) -> None:
        """
        Add an edge u -> v.
        If undirected, also adds v -> u.
        """
        self.add_vertex(u)
        self.add_vertex(v)

        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    def neighbors(self, v: int) -> List[int]:
        return self.adj.get(v, [])

    def vertices(self) -> List[int]:
        return list(self.adj.keys())

    def has_edge(self, u: int, v: int) -> bool:
        """
        Edge check is O(deg(u)) since we scan u's neighbor list.
        """
        return v in self.adj.get(u, [])

    def __repr__(self) -> str:
        return f"GraphAdjList(directed={self.directed}, V={len(self.adj)})"