from itertools import combinations, permutations

R = 1949
CLASS_CODES = [3, 6, 7, 10, 11, 15, 21, 23, 25, 27, 30, 31, 63]
EDGE_ORDER = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
CLASS_TABLE = {code: number for number, code in enumerate(CLASS_CODES, 1)}


def edges_from_code(code):
    edges = set()
    for bit, edge in enumerate(EDGE_ORDER):
        if code & (1 << bit):
            edges.add(edge)
    return edges


def smallest_code(edges):
    best = 64
    for order in permutations(range(3)):
        code = 0
        for bit, (start, end) in enumerate(EDGE_ORDER):
            if (order[start], order[end]) in edges:
                code += 1 << bit
        best = min(best, code)
    return best


CANONICAL_CODES = [smallest_code(edges_from_code(code)) for code in range(64)]


def canonical_code(a, b, c, edges):
    if len({a, b, c}) != 3:
        raise ValueError("A triad needs three different nodes.")
    nodes = (a, b, c)
    code = 0
    for bit, (start, end) in enumerate(EDGE_ORDER):
        if (nodes[start], nodes[end]) in edges:
            code += 1 << bit
    return CANONICAL_CODES[code]


def triad_class(a, b, c, edges):
    code = canonical_code(a, b, c, edges)
    if code not in CLASS_TABLE:
        raise ValueError("This triad is disconnected.")
    return CLASS_TABLE[code]


def count_triads(edges):
    edges = set(edges)
    if any(start == end for start, end in edges):
        raise ValueError("Remove self-loops before counting triads.")

    neighbours = {}
    for start, end in edges:
        neighbours.setdefault(start, set()).add(end)
        neighbours.setdefault(end, set()).add(start)

    triples = set()
    for centre, nearby in neighbours.items():
        for first, second in combinations(sorted(nearby), 2):
            triples.add(tuple(sorted((centre, first, second))))

    counts = [0] * 13
    for a, b, c in triples:
        number = triad_class(a, b, c, edges)
        counts[number - 1] += 1
    return counts


def census(edges):
    return count_triads(edges)


def brute_force_counts(nodes, edges):
    edges = set(edges)
    counts = [0] * 13
    for a, b, c in combinations(sorted(set(nodes)), 3):
        code = canonical_code(a, b, c, edges)
        if code in CLASS_TABLE:
            counts[CLASS_TABLE[code] - 1] += 1
    return counts


def hand_example():
    edges = {(1, 0), (2, 0)}
    codes = []
    for order in permutations(range(3)):
        code = 0
        for bit, (start, end) in enumerate(EDGE_ORDER):
            if (order[start], order[end]) in edges:
                code += 1 << bit
        codes.append(code)
    assert min(codes) == 10
    assert triad_class(0, 1, 2, edges) == 4
    print("Hand example: edges 1 -> 0 and 2 -> 0")
    print("Codes for the six orders:", codes)
    print("Minimum code = 10, so the answer is Class 4.")


def networkx_check(nodes, edges, counts):
    import networkx as nx

    name_to_index = {}
    for index, code in enumerate(CLASS_CODES):
        example = nx.DiGraph()
        example.add_nodes_from(range(3))
        example.add_edges_from(edges_from_code(code))
        result = nx.triadic_census(example)
        name = next(name for name, count in result.items() if count == 1)
        name_to_index[name] = index

    graph = nx.DiGraph()
    graph.add_nodes_from(nodes)
    graph.add_edges_from(edges)
    result = nx.triadic_census(graph)
    for name, index in name_to_index.items():
        assert result[name] == counts[index], f"Count mismatch for {name}"
    return name_to_index


def run_tests(use_networkx=False):
    assert len(set(CANONICAL_CODES)) == 16
    for number, code in enumerate(CLASS_CODES, 1):
        edges = edges_from_code(code)
        expected = [0] * 13
        expected[number - 1] = 1
        assert canonical_code(0, 1, 2, edges) == code
        assert count_triads(edges) == expected
        for names in permutations((10, 20, 30)):
            renamed = {(names[a], names[b]) for a, b in edges}
            assert triad_class(10, 20, 30, renamed) == number

    connected_codes = set()
    for code in range(64):
        edges = edges_from_code(code)
        pairs = {tuple(sorted(edge)) for edge in edges}
        counts = count_triads(edges)
        if len(pairs) >= 2:
            connected_codes.add(canonical_code(0, 1, 2, edges))
            assert sum(counts) == 1
        else:
            assert counts == [0] * 13
            try:
                triad_class(0, 1, 2, edges)
            except ValueError:
                pass
            else:
                raise AssertionError("Disconnected triple accepted.")
    assert sorted(connected_codes) == CLASS_CODES

    possible_edges = [(a, b) for a in range(4) for b in range(4) if a != b]
    for mask in range(1 << len(possible_edges)):
        edges = {edge for bit, edge in enumerate(possible_edges) if mask & (1 << bit)}
        counts = count_triads(edges)
        assert counts == brute_force_counts(range(5), edges)
        if use_networkx:
            networkx_check(range(5), edges, counts)

    complete = set(possible_edges)
    assert count_triads(complete) == [0] * 12 + [4]
    assert count_triads([]) == [0] * 13
    assert count_triads([(1, 2)]) == [0] * 13
    assert census(complete) == count_triads(complete)
    try:
        count_triads([(1, 1)])
    except ValueError:
        pass
    else:
        raise AssertionError("Self-loop accepted.")
    try:
        triad_class(1, 1, 2, set())
    except ValueError:
        pass
    else:
        raise AssertionError("Repeated node accepted.")
    print("Passed: 13 shapes, relabellings, 64 configurations and 4096 graph checks.")
    if use_networkx:
        print("Passed: optional NetworkX comparison with empirical class mapping.")


if __name__ == "__main__":
    import sys

    hand_example()
    run_tests("--networkx" in sys.argv)
