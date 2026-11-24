def build_subgraph(all_edges, dept_nodes):
    """
    Builds the induced subgraph G[V_D]:
    keeps only edges (u, v) where BOTH u and v belong to dept_nodes.
    """
    nodes = set(dept_nodes)
    sub_edges = []

    for u, v in all_edges:
        if u in nodes and v in nodes:
            sub_edges.append((u, v))

    return nodes, sorted(sub_edges)


def print_t2_results(dept_a, nodes_a, edges_a, dept_b, nodes_b, edges_b):
    """Prints the T2 deliverable: node and edge counts of each subgraph."""
    print("\n=== T2: INDUCED SUBGRAPHS ===")
    print(f"Department A (Dept {dept_a}): {len(nodes_a)} nodes, {len(edges_a)} edges")
    print(f"Department B (Dept {dept_b}): {len(nodes_b)} nodes, {len(edges_b)} edges")