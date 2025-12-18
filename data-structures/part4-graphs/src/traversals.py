"""
Lightweight BFS/DFS utilities.

I included these because they demonstrate how graph representation affects runtime:
- With adjacency lists, traversals are typically O(V + E) because we scan each edge list.
- With adjacency matrices, neighbor scanning is O(V) per node, which often becomes O(V^2).

These functions work with either representation as long as the object provides:
- neighbors(v) -> list[int]
"""

from __future__ import annotations
from collections import deque
from typing import List, Set, Protocol


class NeighborGraph(Protocol):
    def neighbors(self, v: int) -> List[int]:
        ...


def bfs(graph: NeighborGraph, start: int) -> List[int]:
    visited: Set[int] = set()
    order: List[int] = []

    q = deque([start])
    visited.add(start)

    while q:
        v = q.popleft()
        order.append(v)

        for nxt in graph.neighbors(v):
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)

    return order


def dfs(graph: NeighborGraph, start: int) -> List[int]:
    visited: Set[int] = set()
    order: List[int] = []

    def _dfs(v: int) -> None:
        visited.add(v)
        order.append(v)
        for nxt in graph.neighbors(v):
            if nxt not in visited:
                _dfs(nxt)

    _dfs(start)
    return order

