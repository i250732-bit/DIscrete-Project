import math
from t4_census import count_triads
from t5_randomize import randomize


def compute_zscores(dept_label, real_edges, real_counts, num_random, swap_factor, base_seed):
    """
    Runs null model sampling and computes mean, population std, Z-score,
    and status (Motif / Anti-motif / Neutral) for Classes 1..13.
    """
    attempts = swap_factor * len(real_edges)
    samples = {cls: [] for cls in range(1, 14)}

    # Generate each random graph from the original real_edges
    for i in range(num_random):
        rand_edges = randomize(real_edges, attempts, base_seed + i)
        rand_counts = count_triads(rand_edges)
        for cls in range(1, 14):
            samples[cls].append(rand_counts[cls])

    print(f"  {dept_label}: {num_random} random graphs x {attempts} swaps done (degree checks passed)")

    # Compute mean, population std, and Z-score for each class
    results = {}
    for cls in range(1, 14):
        values = samples[cls]
        mean = sum(values) / num_random

        # Population standard deviation (divide by N)
        squared_diffs = [(x - mean) ** 2 for x in values]
        std = math.sqrt(sum(squared_diffs) / num_random)

        if std == 0:
            z = 0.0
        else:
            z = (real_counts[cls] - mean) / std

        if z > 2:
            status = "Motif"
        elif z < -2:
            status = "Anti-motif"
        else:
            status = "Neutral"

        results[cls] = {
            "real": real_counts[cls],
            "mean": mean,
            "std": std,
            "z": z,
            "status": status,
        }

    return results


def print_t6_results(res_a, res_b, dept_a, dept_b):
    """Prints the T6 deliverable: 13 Z-scores for both departments."""
    print(f"\n=== T6: Z-SCORES (Dept {dept_a} vs Dept {dept_b}) ===")
    print(
        f"{'Class':>5} | {'Real A':>7} {'Mean A':>9} {'Std A':>8} {'Z A':>8} | "
        f"{'Real B':>7} {'Mean B':>9} {'Std B':>8} {'Z B':>8}"
    )
    print("-" * 79)
    for cls in range(1, 14):
        a = res_a[cls]
        b = res_b[cls]
        print(
            f"{cls:>5} | {a['real']:>7} {a['mean']:>9.2f} {a['std']:>8.2f} {a['z']:>8.2f} | "
            f"{b['real']:>7} {b['mean']:>9.2f} {b['std']:>8.2f} {b['z']:>8.2f}"
        )


def print_t8_helper(res_a, res_b, dept_a, dept_b):
    """Summarizes motifs, anti-motifs, and top differences to write Task T8."""
    print("\n=== T8 HELPER: MOTIFS & BIGGEST DIFFERENCES ===")
    for dept_id, res in ((dept_a, res_a), (dept_b, res_b)):
        motifs = [c for c in range(1, 14) if res[c]["z"] > 2]
        anti = [c for c in range(1, 14) if res[c]["z"] < -2]
        print(f"  Dept {dept_id} -> Motifs (Z > 2): {motifs} | Anti-motifs (Z < -2): {anti}")

    top_diff = sorted(range(1, 14), key=lambda c: -abs(res_a[c]["z"] - res_b[c]["z"]))[:3]
    print("  Top 3 largest |Z_A - Z_B| differences:")
    for c in top_diff:
        za, sa = res_a[c]["z"], res_a[c]["status"]
        zb, sb = res_b[c]["z"], res_b[c]["status"]
        print(f"    Class {c}: Dept {dept_a} Z={za:.2f} ({sa}) vs Dept {dept_b} Z={zb:.2f} ({sb})")