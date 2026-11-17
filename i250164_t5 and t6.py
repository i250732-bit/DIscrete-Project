"""
Member 3: Null Model (T5) and Statistical Significance / Z-Scores (T6)
"""

import random
from collections import Counter


# ---------------------------------------------------------------------------
# T5 - Null model: double-edge swaps
# ---------------------------------------------------------------------------
def randomize(edges, attempts, seed):
    """Return a randomised copy of `edges` after `attempts` swap attempts.

    One attempt: pick edges (a,b) and (c,d) uniformly from the current edge
    list; replace them with (a,d) and (c,b). Reject (no change) if a == d,
    c == b, (a,d) in E or (c,b) in E. Rejected attempts still count.
    """
    rng = random.Random(seed)
    el = list(edges)
    es = set(el)
    m = len(el)

    out_before = Counter(u for u, _ in el)
    in_before = Counter(v for _, v in el)

    for _ in range(attempts):
        i = rng.randrange(m)
        j = rng.randrange(m)
        a, b = el[i]
        c, d = el[j]
        if a == d or c == b or (a, d) in es or (c, b) in es:
            continue
        es.discard((a, b))
        es.discard((c, d))
        es.add((a, d))
        es.add((c, b))
        el[i] = (a, d)
        el[j] = (c, b)

    # Required invariant assertions: degree & edge-count preservation
    assert len(es) == m and len(set(el)) == m, "graph is no longer simple"
    assert all(u != v for u, v in el), "self-loop created"
    assert Counter(u for u, _ in el) == out_before, "out-degrees changed"
    assert Counter(v for _, v in el) == in_before, "in-degrees changed"
    return el


# ---------------------------------------------------------------------------
# T6 - Z-scores, motif / anti-motif flagging, and Z tables
# ---------------------------------------------------------------------------
def z_scores(real, samples):
    """Z_k = (N_k(G) - mu_k) / sigma_k with the population std; Z = 0 if sigma = 0."""
    n = len(samples)
    z, mu, sd = [], [], []
    for k in range(13):
        xs = [s[k] for s in samples]
        m = sum(xs) / n
        var = sum((x - m) ** 2 for x in xs) / n
        s = var ** 0.5
        mu.append(m)
        sd.append(s)
        z.append(0.0 if s == 0 else (real[k] - m) / s)
    return z, mu, sd


def classify_motifs(z_vals, threshold=2.0):
    """Flag each triad class (1..13) as 'motif', 'anti-motif', or '-'."""
    flags = []
    for z in z_vals:
        if z > threshold:
            flags.append("motif")
        elif z < -threshold:
            flags.append("anti-motif")
        else:
            flags.append("-")
    return flags


def run_null_model_and_stats(label, edges, count_triads_fn, n_random=32, attempt_factor=10, base_seed=1949):
    """Run the ensemble of `n_random` randomized networks using per-network seeds `base_seed + i`."""
    real = count_triads_fn(edges)
    attempts = attempt_factor * len(edges)
    samples = []

    for i in range(n_random):
        rnd = randomize(edges, attempts, base_seed + i)
        samples.append(count_triads_fn(rnd))

    z, mu, sd = z_scores(real, samples)
    flags = classify_motifs(z)
    print(f"  {label}: {n_random} random graphs x {attempts} attempts done (degree asserts passed)")
    return real, mu, sd, z, flags


def print_z_table(dA, realA, muA, sdA, zA, dB, realB, muB, sdB, zB):
    """Print the formatted Z-score comparison table and motif/anti-motif summary."""
    print("\nT6 - Z-scores (mu, sigma are over the random graphs)")
    print(f"{'class':>5} | {'real':>8} {'mu':>10} {'sigma':>9} {'Z':>8} {'flag':>10} | "
          f"{'real':>8} {'mu':>10} {'sigma':>9} {'Z':>8} {'flag':>10}")
    flagsA = classify_motifs(zA)
    flagsB = classify_motifs(zB)

    for k in range(13):
        print(f"{k+1:>5} | {realA[k]:>8} {muA[k]:>10.2f} {sdA[k]:>9.2f} {zA[k]:>8.2f} {flagsA[k]:>10} | "
              f"{realB[k]:>8} {muB[k]:>10.2f} {sdB[k]:>9.2f} {zB[k]:>8.2f} {flagsB[k]:>10}")

    print("\nMotif / Anti-motif summary:")
    for lab, z in ((dA, zA), (dB, zB)):
        mot = [k + 1 for k in range(13) if z[k] > 2]
        anti = [k + 1 for k in range(13) if z[k] < -2]
        print(f"  Dept {lab}: motifs {mot}, anti-motifs {anti}")