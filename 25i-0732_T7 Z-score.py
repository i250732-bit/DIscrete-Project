import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def make_chart(zA, zB, dA, dB, R, path):
    """Plot grouped bar chart of Z-scores for Dept A vs Dept B across 13 triad classes."""
    xs = list(range(1, 14))
    w = 0.38
    fig, ax = plt.subplots(figsize=(11, 5.5))

    ax.bar([x - w / 2 for x in xs], zA, w, label=f"Dept {dA}")
    ax.bar([x + w / 2 for x in xs], zB, w, label=f"Dept {dB}")

    ax.axhline(2, color="k", linestyle="--", linewidth=1, label="Significance threshold (±2)")
    ax.axhline(-2, color="k", linestyle="--", linewidth=1)
    ax.axhline(0, color="k", linewidth=0.6)

    ax.set_xticks(xs)
    ax.set_xlabel("Triad Class")
    ax.set_ylabel("Z-score")
    ax.set_title(f"Triad Z-scores: Dept {dA} vs Dept {dB} (R = {R})")
    ax.legend()

    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)