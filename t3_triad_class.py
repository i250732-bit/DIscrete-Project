# The 13 connected canonical codes from the assignment handout (Classes 1..13)
CLASS_CODES = [3, 6, 7, 10, 11, 15, 21, 23, 25, 27, 30, 31, 63]
CODE_TO_CLASS = {code: index + 1 for index, code in enumerate(CLASS_CODES)}

# All 6 possible orderings (permutations) of 3 nodes
ALL_ORDERINGS = [
    (0, 1, 2),
    (0, 2, 1),
    (1, 0, 2),
    (1, 2, 0),
    (2, 0, 1),
    (2, 1, 0),
]


def get_6bit_code(x0, x1, x2, edge_set):
    """
    Computes the 6-bit integer for a specific ordering (x0, x1, x2):
      Bit 0 (value  1): x0 -> x1
      Bit 1 (value  2): x0 -> x2
      Bit 2 (value  4): x1 -> x0
      Bit 3 (value  8): x1 -> x2
      Bit 4 (value 16): x2 -> x0
      Bit 5 (value 32): x2 -> x1
    """
    code = 0
    if (x0, x1) in edge_set:
        code += 1
    if (x0, x2) in edge_set:
        code += 2
    if (x1, x0) in edge_set:
        code += 4
    if (x1, x2) in edge_set:
        code += 8
    if (x2, x0) in edge_set:
        code += 16
    if (x2, x1) in edge_set:
        code += 32
    return code


def canonical_code(a, b, c, edge_set):
    """Finds the minimum 6-bit code across all 6 orderings of (a, b, c)."""
    nodes = (a, b, c)
    smallest_code = 64  # Larger than the maximum possible 6-bit value (63)

    for p0, p1, p2 in ALL_ORDERINGS:
        code = get_6bit_code(nodes[p0], nodes[p1], nodes[p2], edge_set)
        if code < smallest_code:
            smallest_code = code

    return smallest_code


def triad_class(a, b, c, edge_set):
    """
    Returns the triad class (1 to 13) for connected triad {a, b, c}.
    Raises ValueError if the triad is not connected.
    """
    code = canonical_code(a, b, c, edge_set)
    if code not in CODE_TO_CLASS:
        raise ValueError(f"Triad ({a}, {b}, {c}) is disconnected (code={code}).")
    return CODE_TO_CLASS[code]