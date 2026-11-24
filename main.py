#!/usr/bin/env python3
"""
CS1005 - Discrete Structures (Fall 2026) - Course Project
Finding Network Motifs in an Email Network (SNAP email-Eu-core)

=== GROUP PARAMETERS ===
Roll-number tails : 0732, 0164, 1053
R                 : 732 + 164 + 1053 = 1949
Pair number       : 1949 mod 190 = 49  -> pair (2, 15) of Top-20 list
Random networks   : 20 + (1949 mod 31) = 47
Swap attempts     : (5 + (1949 mod 6)) * |E| = 10 * |E|
Random seed       : 1949  (random network i uses seed 1949 + i)

How to run:
    python main.py              # run T1 through T7
    python main.py --verify     # also verify T4 counts (brute-force + networkx)
"""

import json
import os
import sys

from t1_data_params import (
    ROLL_LAST4,
    download_files,
    load_clean_edges,
    load_departments,
    get_top_20_departments,
    compute_parameters,
    print_t1_results,
)
from t2_subgraphs import build_subgraph, print_t2_results
from t4_census import count_triads, print_t4_results
from t6_zscores import compute_zscores, print_t6_results, print_t8_helper
from t7_chart import save_zscore_chart
from verify import verify_department


def save_json(filepath, params, top_20, res_a, res_b):
    """Saves numeric outputs to JSON for easy use in slides and README."""
    dA = str(params["dept_A"])
    dB = str(params["dept_B"])
    output = {
        "R": params["R"],
        "pair_number": params["pair_number"],
        "pair_indices": list(params["pair_indices"]),
        "departments": [params["dept_A"], params["dept_B"]],
        "num_random": params["num_random"],
        "swap_factor": params["swap_factor"],
        "seed": params["seed"],
        "top20": top_20,
        "counts": {
            dA: [res_a[c]["real"] for c in range(1, 14)],
            dB: [res_b[c]["real"] for c in range(1, 14)],
        },
        "mean": {
            dA: [res_a[c]["mean"] for c in range(1, 14)],
            dB: [res_b[c]["mean"] for c in range(1, 14)],
        },
        "std": {
            dA: [res_a[c]["std"] for c in range(1, 14)],
            dB: [res_b[c]["std"] for c in range(1, 14)],
        },
        "z_scores": {
            dA: [res_a[c]["z"] for c in range(1, 14)],
            dB: [res_b[c]["z"] for c in range(1, 14)],
        },
    }
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=2)
    print(f"  JSON saved to: {filepath}")


def main():
    do_verify = "--verify" in sys.argv
    out_dir = "results"
    os.makedirs(out_dir, exist_ok=True)

    # T1: Load/clean data, Top-20 list, derived parameters
    edge_file, dept_file = download_files("data")
    raw_lines, all_edges = load_clean_edges(edge_file)
    node_to_dept, dept_to_nodes = load_departments(dept_file)
    top_20, internal_edges = get_top_20_departments(all_edges, node_to_dept, dept_to_nodes)

    params = compute_parameters(ROLL_LAST4, top_20)
    print_t1_results(raw_lines, all_edges, node_to_dept, top_20, internal_edges, params)

    dept_a = params["dept_A"]
    dept_b = params["dept_B"]

    # T2: Build induced subgraphs for Department A and Department B
    nodes_a, edges_a = build_subgraph(all_edges, dept_to_nodes[dept_a])
    nodes_b, edges_b = build_subgraph(all_edges, dept_to_nodes[dept_b])
    print_t2_results(dept_a, nodes_a, edges_a, dept_b, nodes_b, edges_b)

    # T3 & T4: Classify and count all 13 connected triad classes
    counts_a = count_triads(edges_a)
    counts_b = count_triads(edges_b)
    print_t4_results(counts_a, counts_b, dept_a, dept_b)

    if do_verify:
        print("\n=== VERIFYING T4 COUNTS ===")
        verify_department(dept_a, nodes_a, edges_a, counts_a)
        verify_department(dept_b, nodes_b, edges_b, counts_b)

    # T5 & T6: Randomize null model (with asserts) and compute Z-scores
    print("\n=== T5 & T6: NULL MODEL SIMULATIONS ===")
    res_a = compute_zscores(
        f"Dept {dept_a}",
        edges_a,
        counts_a,
        params["num_random"],
        params["swap_factor"],
        params["seed"],
    )
    res_b = compute_zscores(
        f"Dept {dept_b}",
        edges_b,
        counts_b,
        params["num_random"],
        params["swap_factor"],
        params["seed"],
    )
    print_t6_results(res_a, res_b, dept_a, dept_b)

    # T7: Grouped bar chart with R in the title
    chart_path = os.path.join(out_dir, f"zscores_R{params['R']}.png")
    save_zscore_chart(res_a, res_b, dept_a, dept_b, params["R"], chart_path)

    # T8 helper & JSON export
    print_t8_helper(res_a, res_b, dept_a, dept_b)
    json_path = os.path.join(out_dir, f"results_R{params['R']}.json")
    save_json(json_path, params, top_20, res_a, res_b)


if __name__ == "__main__":
    main()