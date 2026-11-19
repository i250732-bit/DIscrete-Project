from t3_triad_class import CLASS_CODES, CODE_TO_CLASS, canonical_code


def brute_force_counts(nodes, edges):
    """Checks all C(n, 3) triples. Used ONLY to verify T4 counts."""
    node_list = sorted(nodes)
    edge_set = set(edges)
    counts = {cls: 0 for cls in range(1, 14)}
    n = len(node_list)

    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                code = canonical_code(node_list[i], node_list[j], node_list[k], edge_set)
                if code in CODE_TO_CLASS:
                    counts[CODE_TO_CLASS[code]] += 1

    return counts


def networkx_check(nodes, edges, our_counts):
    """Optional check against nx.triadic_census (verification only)."""
    import networkx as nx

    edge_of_bit = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
    nx_name_to_class = {}

    for idx, code in enumerate(CLASS_CODES):
        cls = idx + 1
        small_g = nx.DiGraph()
        small_g.add_nodes_from([0, 1, 2])
        for bit in range(6):
            if (code // (2 ** bit)) % 2 == 1:
                small_g.add_edge(*edge_of_bit[bit])
        census = nx.triadic_census(small_g)
        for name, val in census.items():
            if val == 1:
                nx_name_to_class[name] = cls
                break

    G = nx.DiGraph()
    G.add_nodes_from(nodes)
    G.add_edges_from(edges)
    census = nx.triadic_census(G)

    for name, cls in nx_name_to_class.items():
        assert census[name] == our_counts[cls], f"Mismatch on Class {cls} ({name})"


def verify_department(dept_id, nodes, edges, our_counts):
    """Runs brute-force and optional networkx verification for one department."""
    assert brute_force_counts(nodes, edges) == our_counts, f"Brute-force mismatch for Dept {dept_id}"
    print(f"  Dept {dept_id}: matches brute-force C(n,3) counts [OK]")

    try:
        networkx_check(nodes, edges, our_counts)
        print(f"  Dept {dept_id}: matches nx.triadic_census (check only) [OK]")
    except ImportError:
        print(f"  Dept {dept_id}: networkx not installed (skipped)")
