from t3_triad_class import CLASS_CODES, triad_class


def count_triads(edges):
    """
    Counts all 13 connected triad classes in a simple directed graph.
    Idea: every connected triad has at least one center node connected
    (in either direction) to the other two nodes.
    """
    edge_set = set(edges)

    # Step 1: Build undirected neighbor sets for every active node
    neighbors = {}
    for u, v in edge_set:
        if u not in neighbors:
            neighbors[u] = set()
        if v not in neighbors:
            neighbors[v] = set()
        neighbors[u].add(v)
        neighbors[v].add(u)

    # Step 2: Pick pairs of neighbors of each node; deduplicate with a set
    connected_triads = set()
    for center, nbr_set in neighbors.items():
        nbr_list = sorted(nbr_set)
        total = len(nbr_list)
        for i in range(total):
            for j in range(i + 1, total):
                triad = tuple(sorted((center, nbr_list[i], nbr_list[j])))
                connected_triads.add(triad)

    # Step 3: Classify each unique connected triad
    counts = {cls: 0 for cls in range(1, 14)}
    for a, b, c in connected_triads:
        cls = triad_class(a, b, c, edge_set)
        counts[cls] += 1

    return counts


def print_t4_results(counts_a, counts_b, dept_a, dept_b):
    """Prints the T4 deliverable: 13 triad counts for both departments."""
    print("\n=== T4: REAL TRIAD COUNTS N_k(G) ===")
    print(f"{'Class':>5} | {'Code':>4} | {'Dept ' + str(dept_a):>10} | {'Dept ' + str(dept_b):>10}")
    print("-" * 40)
    for cls in range(1, 14):
        code = CLASS_CODES[cls - 1]
        print(f"{cls:>5} | {code:>4} | {counts_a[cls]:>10} | {counts_b[cls]:>10}")