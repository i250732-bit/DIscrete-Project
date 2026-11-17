import gzip
import itertools
import os
import urllib.request
from collections import Counter

URLS = {
    email-Eu-core.txt.gz httpssnap.stanford.edudataemail-Eu-core.txt.gz,
    email-Eu-core-department-labels.txt.gz httpssnap.stanford.edudataemail-Eu-core-department-labels.txt.gz,
}


def _fetch_file(filename, data_dir=data)
    os.makedirs(data_dir, exist_ok=True)
    path = os.path.join(data_dir, filename)
    if not os.path.exists(path)
        url = URLS[filename]
        print(fDownloading {url} - {path})
        urllib.request.urlretrieve(url, path)
    return path


def _read_pairs(path)
    with gzip.open(path, rt) as f
        for line in f
            parts = line.split()
            if len(parts) = 2
                yield int(parts[0]), int(parts[1])


def derive_params(R)
    Derive all T1 group parameters deterministically from R.
    pairs = list(itertools.combinations(range(20), 2))  # 190 pairs, lexicographic
    pair_no = R % 190
    pair_i, pair_j = pairs[pair_no]
    return {
        R R,
        pair_no pair_no,
        pair_i pair_i,
        pair_j pair_j,
        n_random 20 + (R % 31),
        attempt_factor 5 + (R % 6),
        seed R,
    }


def load_edges(data_dir=data)
    Load and clean directed edges (drops self-loops and duplicate edges).
    path = _fetch_file(email-Eu-core.txt.gz, data_dir)
    raw = list(_read_pairs(path))
    edges = sorted({(u, v) for u, v in raw if u != v})
    return edges


def load_departments(data_dir=data)
    Load node - department mapping.
    path = _fetch_file(email-Eu-core-department-labels.txt.gz, data_dir)
    return dict(_read_pairs(path))


def top20(edges, dept)
    Return the top 20 departments ranked by internal edge count (ties broken by dept ID).
    internal = Counter()
    for u, v in edges
        if u in dept and v in dept and dept[u] == dept[v]
            internal[dept[u]] += 1
    ranked = sorted(set(dept.values()), key=lambda d (-internal[d], d))
    return ranked[20], internal


def subgraph(edges, dept, d)
    Return (nodes, induced_edges) for department d.
    nodes = sorted(n for n, x in dept.items() if x == d)
    member_set = set(nodes)
    sub_edges = sorted((u, v) for u, v in edges if u in member_set and v in member_set)
    return nodes, sub_edges