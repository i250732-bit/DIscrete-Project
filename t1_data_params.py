import gzip
import os
import urllib.request

# Last 4 digits of each group member's roll number
ROLL_LAST4 = [732, 164, 1053]

DATA_URLS = {
    "email-Eu-core.txt.gz":
        "https://snap.stanford.edu/data/email-Eu-core.txt.gz",
    "email-Eu-core-department-labels.txt.gz":
        "https://snap.stanford.edu/data/email-Eu-core-department-labels.txt.gz",
}


def download_files(data_dir="data"):
    """Downloads SNAP dataset files into data_dir if not already downloaded."""
    os.makedirs(data_dir, exist_ok=True)
    saved_paths = {}

    for filename, url in DATA_URLS.items():
        path = os.path.join(data_dir, filename)
        if not os.path.exists(path):
            print(f"Downloading {filename}...")
            urllib.request.urlretrieve(url, path)
        saved_paths[filename] = path

    return (
        saved_paths["email-Eu-core.txt.gz"],
        saved_paths["email-Eu-core-department-labels.txt.gz"],
    )


def open_any_file(filepath):
    """Opens either a .gz compressed file or a normal .txt file."""
    if filepath.endswith(".gz"):
        return gzip.open(filepath, "rt", encoding="utf-8")
    return open(filepath, "r", encoding="utf-8")


def load_clean_edges(filepath):
    """
    Reads all directed edges (u, v).
    Removes self-loops (u == v) and duplicate edges so the graph is simple.
    """
    raw_lines = 0
    unique_edges = set()

    with open_any_file(filepath) as file:
        for line in file:
            parts = line.split()
            if len(parts) < 2:
                continue
            raw_lines += 1
            u = int(parts[0])
            v = int(parts[1])
            if u != v:
                unique_edges.add((u, v))

    return raw_lines, sorted(unique_edges)


def load_departments(filepath):
    """Reads node -> department and department -> set of nodes."""
    node_to_dept = {}
    dept_to_nodes = {}

    with open_any_file(filepath) as file:
        for line in file:
            parts = line.split()
            if len(parts) < 2:
                continue
            node = int(parts[0])
            dept = int(parts[1])
            node_to_dept[node] = dept

            if dept not in dept_to_nodes:
                dept_to_nodes[dept] = set()
            dept_to_nodes[dept].add(node)

    return node_to_dept, dept_to_nodes


def get_top_20_departments(edges, node_to_dept, dept_to_nodes):
    """
    Ranks departments by number of internal edges (both endpoints in same dept).
    Largest edge count first; ties broken by smaller department ID.
    """
    internal_edges = {}
    for dept in dept_to_nodes:
        internal_edges[dept] = 0

    for u, v in edges:
        if u in node_to_dept and v in node_to_dept:
            if node_to_dept[u] == node_to_dept[v]:
                dept = node_to_dept[u]
                internal_edges[dept] += 1

    all_depts = list(dept_to_nodes.keys())
    all_depts.sort(key=lambda d: (-internal_edges[d], d))

    top_20 = all_depts[:20]
    return top_20, internal_edges


def compute_parameters(roll_last4, top_20):
    """Computes R and all required project parameters from the handout formulas."""
    R = sum(roll_last4)

    # Build all 190 pairs (i, j) where 0 <= i < j <= 19 in lexicographic order
    pairs = []
    for i in range(20):
        for j in range(i + 1, 20):
            pairs.append((i, j))

    pair_number = R % 190
    i, j = pairs[pair_number]

    return {
        "roll_last4": roll_last4,
        "R": R,
        "pair_number": pair_number,
        "pair_indices": (i, j),
        "dept_A": top_20[i],
        "dept_B": top_20[j],
        "num_random": 20 + (R % 31),
        "swap_factor": 5 + (R % 6),
        "seed": R,
    }


def print_t1_results(raw_lines, edges, node_to_dept, top_20, internal_edges, params):
    """Prints the T1 deliverable: cleaned graph stats, Top-20 list, and parameters."""
    i, j = params["pair_indices"]
    dA = params["dept_A"]
    dB = params["dept_B"]

    print("=== T1: DATASET & DERIVED PARAMETERS ===")
    print(f"Raw edge lines     : {raw_lines}")
    print(f"Clean simple edges : {len(edges)}")
    print(f"Labeled nodes      : {len(node_to_dept)}")
    print(f"Departments        : {len(internal_edges)}")
    print(f"Roll-number tails  : {params['roll_last4']}")
    print(f"R                  : {params['R']}")
    print(f"Pair number        : {params['pair_number']} -> indices ({i}, {j})")
    print(f"Department A       : top-20[{i}] = Dept {dA} ({internal_edges[dA]} internal edges)")
    print(f"Department B       : top-20[{j}] = Dept {dB} ({internal_edges[dB]} internal edges)")
    print(f"Random networks    : {params['num_random']}")
    print(f"Swap attempts      : {params['swap_factor']} * |E|")
    print(f"Random seed        : {params['seed']} (network i uses seed R + i)")
    print(f"Top-20 list        : {top_20}")