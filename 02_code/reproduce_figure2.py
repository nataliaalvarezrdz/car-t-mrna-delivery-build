
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Locate the project and its files.
ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "01_original_data" / "source_data_fig2.xlsx"
OUT = ROOT / "03_results"
OUT.mkdir(exist_ok=True)

# Map Excel sheets to biological preparations.
PANELS = {
    "Fig. 2e": "Jurkat cells",
    "Fig. 2f": "Primary murine T cells",
    "Fig. 2g": "PBMCs",
}

# Original labels verified in the Excel workbook.
EXPECTED_LABELS = {
    "Fig. 2e": "Jurkat cell",
    "Fig. 2f": "Murine primary T cells",
    "Fig. 2g": "PBMCs",
}

GROUP_NAMES = ["PBS", "ERTLNPs"]
RESULTS = []

# Process each published figure panel.
for panel, cell_type in PANELS.items():

    df = pd.read_excel(
        SOURCE,
        sheet_name=panel,
        header=None
    )

    # Verify the expected worksheet layout.
    if df.shape != (3, 4):
        raise ValueError(
            f"{panel}: expected 3 rows x 4 columns, "
            f"found {df.shape}"
        )

    # Verify the name of the cell preparation.
    if str(df.iloc[0, 0]).strip() != EXPECTED_LABELS[panel]:
        raise ValueError(
            f"{panel}: unexpected cell header"
        )

    values_by_group = {}

    # PBS is row 1; ERTLNPs is row 2.
    # Python counts rows starting at zero.
    for row, group in [(1, "PBS"), (2, "ERTLNPs")]:

        if str(df.iloc[row, 0]).strip() != group:
            raise ValueError(
                f"{panel}: unexpected group in row {row + 1}"
            )

        vals = pd.to_numeric(
            df.iloc[row, 1:4],
            errors="raise"
        ).to_numpy(dtype=float)

        # Check that we have three valid percentages.
        if (
            len(vals) != 3
            or not np.isfinite(vals).all()
            or (vals < 0).any()
            or (vals > 100).any()
        ):
            raise ValueError(
                f"{panel} {group}: invalid percentages"
            )

        values_by_group[group] = vals

        # Store the descriptive statistics.
        RESULTS.append({
            "Panel": panel,
            "Cell population": cell_type,
            "Group": group,
            "N": len(vals),
            "Mean": float(vals.mean()),
            "SD": float(vals.std(ddof=1))
        })

    # Calculate the values plotted as columns.
    means = [
        values_by_group[g].mean()
        for g in GROUP_NAMES
    ]

    sds = [
        values_by_group[g].std(ddof=1)
        for g in GROUP_NAMES
    ]

    # Create a new plot.
    fig, ax = plt.subplots(figsize=(6.6, 5.3))
    x = np.arange(2)

    # Draw columns representing group means.
    ax.bar(
        x,
        means,
        width=0.52,
        color=["#a7adb7", "#377eb8"],
        edgecolor="#30363d",
        linewidth=0.8,
        zorder=2
    )

    # Add sample standard deviation bars.
    ax.errorbar(
        x,
        means,
        yerr=sds,
        fmt="none",
        ecolor="#252525",
        elinewidth=1.3,
        capsize=5,
        zorder=5
    )

    # Show every original observation.
    for i, g in enumerate(GROUP_NAMES):

        vals = values_by_group[g]

        # Move points slightly apart horizontally.
        xdots = x[i] + np.linspace(
            -0.095,
            0.095,
            len(vals)
        )

        ax.scatter(
            xdots,
            vals,
            s=34,
            color="#151515",
            edgecolors="white",
            linewidths=0.5,
            zorder=6
        )

        # Write the group mean above the column.
        ax.annotate(
            f"{means[i]:.2f}%",
            (x[i], means[i] + sds[i]),
            xytext=(0, 8),
            textcoords="offset points",
            ha="center",
            fontsize=10,
            fontweight="bold"
        )

    # Label axes and experimental conditions.
    ax.set_xticks(
        x,
        ["PBS", "ERTLNPs/mGFP"]
    )

    ax.set_ylabel("GFP-positive cells (%)")
    ax.set_xlabel("Experimental condition")
    ax.set_title(f"{panel} | {cell_type}")

    # Standardize percentage scales.
    ax.set_ylim(0, 100)

    # Improve readability.
    ax.yaxis.grid(
        True,
        alpha=0.2,
        linestyle="--"
    )

    ax.set_axisbelow(True)
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    # Explain the symbols shown in the plot.
    fig.text(
        0.5,
        0.012,
        "Points: individual samples | "
        "Columns: mean | "
        "Error bars: sample SD | n = 3/group",
        ha="center",
        fontsize=8
    )

    fig.tight_layout(rect=[0, 0.04, 1, 1])

    # Save a high-resolution figure.
    path = OUT / f'{panel.replace(". ", "_")}.png'

    fig.savefig(
        path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("Saved:", path.name)

# Export all calculated statistics.
summary = pd.DataFrame(RESULTS)

summary.to_csv(
    OUT / "figure2_summary_results.csv",
    index=False,
    float_format="%.10f"
)

# Record the source file's SHA-256 fingerprint.
sha = hashlib.sha256(
    SOURCE.read_bytes()
).hexdigest()

(OUT / "source_sha256.txt").write_text(
    f"{SOURCE.name}\nSHA256: {sha}\n",
    encoding="utf-8"
)

print(summary.to_string(index=False))
print("ANALYSIS COMPLETE")
