import random


def compute_degrees(edges):
    """Returns two dictionaries: in_degree and out_degree for every node."""
    in_deg = {}
    out_deg = {}

    for u, v in edges:
        out_deg[u] = out_deg.get(u, 0) + 1
        in_deg[v] = in_deg.get(v, 0) + 1

        if u not in in_deg:
            in_deg[u] = 0
        if v not in out_deg:
            out_deg[v] = 0

    return in_deg, out_deg


def check_graph_preserved(original_edges, new_edges):
    """Asserts that the randomized graph is still simple with identical degrees."""
    assert len(new_edges) == len(original_edges), "Edge count changed!"
    assert len(set(new_edges)) == len(original_edges), "Duplicate edge created!"

    for u, v in new_edges:
        assert u != v, "Self-loop created!"

    orig_in, orig_out = compute_degrees(original_edges)
    new_in, new_out = compute_degrees(new_edges)

    assert new_in == orig_in, "In-degrees changed!"
    assert new_out == orig_out, "Out-degrees changed!"


def randomize(edges, attempts, seed):
    """
    Randomizes a graph using `attempts` double-edge swap attempts.
    Swap: (a, b) and (c, d) -> (a, d) and (c, b).
    Rejected attempts leave the graph unchanged and still count toward `attempts`.
    """
    rng = random.Random(seed)
    edge_list = list(edges)
    edge_set = set(edge_list)
    m = len(edge_list)

    if m < 2:
        return edge_list

    for _ in range(attempts):
        # Pick two edges uniformly at random
        i = rng.randrange(m)
        j = rng.randrange(m)
        a, b = edge_list[i]
        c, d = edge_list[j]

        # Reject if self-loop or parallel edge would be created
        # (If i == j, then (a, d) == (a, b) is already in edge_set, so it is rejected)
        if a == d or c == b or (a, d) in edge_set or (c, b) in edge_set:
            continue

        # Perform the swap
        edge_set.remove((a, b))
        edge_set.remove((c, d))
        edge_set.add((a, d))
        edge_set.add((c, b))
        edge_list[i] = (a, d)
        edge_list[j] = (c, b)

    # Required T5 verification check
    check_graph_preserved(edges, edge_list)
    return edge_list