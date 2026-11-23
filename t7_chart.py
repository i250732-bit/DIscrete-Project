import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def save_zscore_chart(res_a, res_b, dept_a, dept_b, R, output_path):
    """Creates and saves the T7 grouped bar chart with R in the title."""
    classes = list(range(1, 14))
    z_a = [res_a[c]["z"] for c in classes]
    z_b = [res_b[c]["z"] for c in classes]

    width = 0.38
    pos_a = [c - width / 2 for c in classes]
    pos_b = [c + width / 2 for c in classes]

    plt.figure(figsize=(11, 5.5))
    plt.bar(pos_a, z_a, width=width, label=f"Dept {dept_a}", color="#2b7bba")
    plt.bar(pos_b, z_b, width=width, label=f"Dept {dept_b}", color="#e07a5f")

    plt.axhline(2, color="black", linestyle="--", linewidth=1.0, label="Threshold (±2)")
    plt.axhline(-2, color="black", linestyle="--", linewidth=1.0)
    plt.axhline(0, color="black", linewidth=0.6)

    plt.xticks(classes, [str(c) for c in classes])
    plt.xlabel("Triad Class (1-13)")
    plt.ylabel("Z-score")
    plt.title(f"Triad Z-scores: Dept {dept_a} vs Dept {dept_b} (R = {R})")
    plt.legend()
    plt.grid(axis="y", alpha=0.25)
    plt.tight_layout()

    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"\n=== T7: CHART SAVED ===\n  Chart written to: {output_path}")