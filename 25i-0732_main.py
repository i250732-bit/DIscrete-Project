#!/usr/bin/env python3
import argparse
import csv
import os

from data_utils import derive_params, load_departments, load_edges, subgraph, top20
from plot import make_chart

# Imports from Member 2 (T3, T4) and Member 3 (T5, T6)
from triads import CLASS_CODES, count_triads, hand_example
from null_model import randomize, z_scores

# ---------------------------------------------------------------------------
# T1 - Group Parameters (TODO: Update ROLL_LAST4 with your group's roll tails)
# ---------------------------------------------------------------------------
ROLL_LAST4 = [732, 164, 1053]
R = sum(ROLL_LAST4)
PARAMS = derive_params(R)

PAIR_NO = PARAMS["pair_no"]
PAIR_I = PARAMS["pair_i"]
PAIR_J = PARAMS["pair_j"]
N_RANDOM = PARAMS["n_random"]
ATTEMPT_FACTOR = PARAMS["attempt_factor"]
SEED = PARAMS["seed"]


def analyse(label, edges):
    real = count_triads(edges)
    attempts = ATTEMPT_FACTOR * len(edges)
    samples = []
    for i in range(N_RANDOM):
        rnd = randomize(edges, attempts, SEED + i)
        samples.append(count_triads(rnd))
    z, mu, sd = z_scores(real, samples)
    print(f"  {label}: {N_RANDOM} random graphs x {attempts} attempts done (degree asserts passed)")
    return real, mu, sd, z


def save_csv(path, dA, resA, dB, resB):
    realA, muA, sdA, zA = resA
    realB, muB, sdB, zB = resB
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "triad_class", "canonical_code",
            f"dept_{dA}_real", f"dept_{dA}_mu", f"dept_{dA}_sigma", f"dept_{dA}_z",
            f"dept_{dB}_real", f"dept_{dB}_mu", f"dept_{dB}_sigma", f"dept_{dB}_z",
        ])
        for k in range(13):
            writer.writerow([
                k + 1, CLASS_CODES[k],
                realA[k], f"{muA[k]:.4f}", f"{sdA[k]:.4f}", f"{zA[k]:.4f}",
                realB[k], f"{muB[k]:.4f}", f"{sdB[k]:.4f}", f"{zB[k]:.4f}",
            ])


def main():
    ap = argparse.ArgumentParser(description="CS1005 Network Motifs Project")
    ap.add_argument("--data-dir", default="data")
    ap.add_argument("--out-dir", default="results")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    # ---- T1: Load Data & Print Parameters
    edges = load_edges(args.data_dir)
    dept = load_departments(args.data_dir)
    top20_depts, internal = top20(edges, dept)
    dA, dB = top20_depts[PAIR_I], top20_depts[PAIR_J]

    print("=== T1: Parameters ===")
    print(f"Roll-number tails : {ROLL_LAST4}")
    print(f"R                 : {R}")
    print(f"Pair number       : R mod 190 = {PAIR_NO} -> (i, j) = ({PAIR_I}, {PAIR_J})")
    print(f"Department A      : top-20[{PAIR_I}] = {dA} ({internal[dA]} internal edges)")
    print(f"Department B      : top-20[{PAIR_J}] = {dB} ({internal[dB]} internal edges)")
    print(f"Random networks   : 20 + (R mod 31) = {N_RANDOM}")
    print(f"Swap attempts     : (5 + (R mod 6)) x |E| = {ATTEMPT_FACTOR} x |E|")
    print(f"Random seed       : {SEED} (network i uses seed R + i)")
    print(f"Top-20 list       : {top20_depts}")

    # ---- T2: Induced Subgraphs
    nodesA, edgesA = subgraph(edges, dept, dA)
    nodesB, edgesB = subgraph(edges, dept, dB)
    print("\n=== T2: Induced Subgraphs ===")
    print(f"Dept {dA}: {len(nodesA)} nodes, {len(edgesA)} edges")
    print(f"Dept {dB}: {len(nodesB)} nodes, {len(edgesB)} edges")

    # ---- T3: Hand Example Verification
    print("\n=== T3: Triad Classification ===")
    hand_example()

    # ---- T4 - T6: Triad Census, Null Model, & Z-Scores
    print("\n=== T4/T5/T6: Counting, Randomisation, Z-Scores ===")
    resA = analyse(f"Dept {dA}", edgesA)
    resB = analyse(f"Dept {dB}", edgesB)

    csv_path = os.path.join(args.out_dir, f"results_R{R}.csv")
    save_csv(csv_path, dA, resA, dB, resB)
    print(f"\nResults table saved to {csv_path}")

    # ---- T7: Visualization
    chart_path = os.path.join(args.out_dir, f"zscores_R{R}.png")
    make_chart(resA[3], resB[3], dA, dB, R, chart_path)
    print(f"T7: Chart written to {chart_path}")


if __name__ == "__main__":
    main()