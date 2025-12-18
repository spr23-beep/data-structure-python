"""
Common sample graph.

Graph shape (undirected):
0 - 1 - 3
|   |
2 - 4
"""

from src.graph_adj_list import GraphAdjList
from src.graph_adj_matrix import GraphAdjMatrix


def build_list_graph() -> GraphAdjList:
    g = GraphAdjList(directed=False)
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]
    for u, v in edges:
        g.add_edge(u, v)
    return g


def build_matrix_graph() -> GraphAdjMatrix:
    g = GraphAdjMatrix(n=5, directed=False)
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]
    for u, v in edges:
        g.add_edge(u, v)
    return g


