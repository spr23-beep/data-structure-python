from src.traversals import bfs, dfs
from examples.build_sample_graph import build_matrix_graph

if __name__ == "__main__":
    g = build_matrix_graph()
    print(g)
    print("Neighbors(1):", g.neighbors(1))
    print("Has edge (1,3)?", g.has_edge(1, 3))

    print("BFS from 0:", bfs(g, 0))
    print("DFS from 0:", dfs(g, 0))
