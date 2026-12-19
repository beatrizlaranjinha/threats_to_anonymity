from pathlib import Path
import csv
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "report" / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

SAGE = "#CCD5AE"
BEIGE = "#E9EDC9"
CORNSILK = "#FEFAE0"
PAPAYA = "#FAEDCD"
BRONZE = "#D4A373"
OUTLINE = "#8C6A52"

plt.rcParams.update({
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 10,
    "legend.fontsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.axisbelow": True,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "pdf.fonttype": 42,
})

with (ROOT / "results/capture_padding_evaluation.csv").open() as f:
    rows = list(csv.DictReader(f))

datasets = [
    ("docker", "Docker", 10),
    ("shadow", "Shadow", 5),
    ("tornet", "tornettools", 5),
]

methods = [
    "Pearson",
    "Cross-Correlation",
    "DTW",
]

strategies = {
    "random": ("Random", SAGE, "-"),
    "constant-rate": ("Constant-rate", BRONZE, "--"),
    "adaptive": ("Adaptive", PAPAYA, "-."),
}

fig, axes = plt.subplots(
    3, 3,
    figsize=(7.1, 5.3),
    sharex=True,
    sharey=True,
)

for i, (dataset, title, chance) in enumerate(datasets):
    for j, method in enumerate(methods):

        ax = axes[i, j]

        subset = [
            r for r in rows
            if r["dataset"] == dataset
            and r["method"] == method
        ]

        baseline = next(
            r for r in subset
            if r["strategy"] == "none"
        )

        for strategy, (label, color, style) in strategies.items():

            points = [(0, float(baseline["top1_accuracy"]) * 100)]

            points += [
                (
                    float(r["overhead_percent"]),
                    float(r["top1_accuracy"]) * 100
                )
                for r in subset
                if r["strategy"] == strategy
            ]

            points.sort()

            line, = ax.plot(
                [p[0] for p in points],
                [p[1] for p in points],
                color=color,
                linestyle=style,
                linewidth=1.8,
                label=label,
            )

            line.set_path_effects([
                pe.Stroke(linewidth=3.0, foreground="#78604C"),
                pe.Normal(),
            ])

        ax.axhline(
            chance,
            color="#888888",
            linestyle=":",
            linewidth=0.9,
            label="Chance",
        )

        ax.set_xscale("symlog", linthresh=10)
        ax.set_xlim(left=0)
        ax.set_ylim(-3, 105)
        ax.set_yticks([0, 25, 50, 75, 100])

        if i == 0:
            ax.set_title(method)

        if j == 0:
            ax.set_ylabel(f"{title}\nAccuracy (%)")

        if i == 2:
            ax.set_xlabel("Overhead (%)")

handles, labels = axes[0, 0].get_legend_handles_labels()

fig.legend(
    handles,
    labels,
    loc="upper center",
    ncol=4,
    frameon=False,
)

fig.tight_layout(rect=[0, 0, 1, 0.94])

fig.savefig(
    FIGURES / "captured_padding_comparison.pdf",
    bbox_inches="tight",
)

plt.close(fig)

print("Created captured_padding_comparison.pdf")
