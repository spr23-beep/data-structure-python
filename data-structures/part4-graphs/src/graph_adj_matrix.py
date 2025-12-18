"""
Adjacency Matrix graph representation.

Core idea:
Store an n x n matrix where mat[u][v] = 1 if edge exists, else 0.

Why it's useful:
- O(1) edge existence check
- Simple representation for dense graphs
Tradeoff:
- Uses O(V^2) memory
"""

from __future__ import annotations
from typing import List


class GraphAdjMatrix:
    def __init__(self, n: int, directed: bool = False) -> None:
        if n <= 0:
            raise ValueError("n must be > 0")

        self.n = n
        self.directed = directed
        self.mat: List[List[int]] = [[0] * n for _ in range(n)]

    def add_edge(self, u: int, v: int) -> None:
        self._check_vertex(u)
        self._check_vertex(v)
        self.mat[u][v] = 1
        if not self.directed:
            self.mat[v][u] = 1

    def has_edge(self, u: int, v: int) -> bool:
        self._check_vertex(u)
        self._check_vertex(v)
        return self.mat[u][v] == 1

    def neighbors(self, u: int) -> List[int]:
        """
        Neighbor iteration is O(V) because we scan the entire row.
        """
        self._check_vertex(u)
        return [v for v in range(self.n) if self.mat[u][v] == 1]

    def vertices(self) -> List[int]:
        return list(range(self.n))

    def _check_vertex(self, v: int) -> None:
        if v < 0 or v >= self.n:
            raise IndexError("vertex out of bounds")

    def __repr__(self) -> str:
        return f"GraphAdjMatrix(directed={self.directed}, V={self.n})"
