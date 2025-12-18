from examples.build_sample_graph import build_list_graph, build_matrix_graph

if __name__ == "__main__":
    gl = build_list_graph()
    gm = build_matrix_graph()

    print("== Representation Comparison (same graph) ==")
    print("Adjacency List neighbors(1):", gl.neighbors(1))
    print("Adjacency Matrix neighbors(1):", gm.neighbors(1))

    print("\nEdge check (1,3):")
    print("List:", gl.has_edge(1, 3), "(scans neighbor list)")
    print("Matrix:", gm.has_edge(1, 3), "(O(1) lookup)")

    print("\nNote:")
    print("- Adjacency List is usually best when E is much smaller than V^2 (sparse graphs).")
    print("- Adjacency Matrix can be simpler and faster for edge checks, but uses much more memory.")


