"""
CAR-T IN VIVO _ FIRST REPRODUCIBLE BUILD

Study:
Cao et al., Nature Materials, 2026-

DOI:
10.1038/s41563-026-02675-7

Objective:
Reproduce descriptive plots for
Figure 2e, Figure 2f and Figure 2g in the paper.
using the original source-data Excel file.

This is a computational reanalysis
of published measurements.
"""

#pathlib helps us work with folders and files.
from pathlib import Path

#pandas reads and processes Excel tables.
import pandas as pd

#NumPy performs numerical calculations.
import numpy as np

#Matplotlib generates scientific figures.
import matplotlib.pyplot as plt

# Find the folder containing the project.
# _file_ refers to this Python script.
# parent is the code folder.
# parent.parent is the project folder.
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define the input file.
EXCEL_FILE = (
PROJECT_DIR
/ "01_original_data"
/ "source_data_fig2.xlsx"
)

# Define the output folder.
RESULTS_DIR = PROJECT_DIR / "03_results"

# Create the output folder if it does not exist.
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# Stop if the Excel file cannot be found.
if not EXCEL_FILE.is_file():
    raise FileNotFoundError(
        f"Excel file not found: {EXCEL_FILE}"
    )

# Each dictionary entry connects
# an Excel worksheet with a cell population.

PANELS = {
    "Fig. 2e": "Jurkat cells",
    "Fig. 2f": "Murine primary T cells",
    "Fig. 2g": "PBMCs",
}

# This list will store the processed results.
results = []

#Process each selected Excel worksheet.
for sheet_name, cell_type in PANELS.items():

    print("\nReading:", sheet_name)

    #Read the worksheet without assigning
    # automatic column names.
    df = pd.read_excel(
        EXCEL_FILE,
        sheet_name=sheet_name,
        header=None
    )

    # The supplied worksheets contain:
    # one header row and two group rows.
    #Each group row has a label and 3 values.
    if df.shape !=(3, 4):
        raise ValueError(
            f"Unexpected sheet size: {sheet_name}, "
            f"shape {df.shape}"
        )

    #  Check the labels in the first column.
    if str(df.iloc[1, 0]).strip() != "PBS":
        raise ValueError("PBS row not found")

    if str(df.iloc[2, 0]).strip() != "ERTLNPs":
        raise ValueError("ERTLNPs row not found")

    # Extract the three numeric measurements.
    pbs_values = pd.to_numeric(
        df.iloc[1, 1:4], errors="raise"
    ).to_numpy(dtype=float)

    ert_values = pd.to_numeric(
        df.iloc[2, 1:4], errors="raise"
    ).to_numpy(dtype=float)

    # Check that all numbers are finite.
    if not np.isfinite(pbs_values).all():
        raise ValueError("Invalid PBS values")

    if not np.isfinite(ert_values).all():
        raise ValueError("Invalid ERTLNPs values")

    # Group the measurements by treatment.
    groups = {
        "PBS": pbs_values,
        "ERTLNPs": ert_values
    }

    for group_name, values in groups.items():

        #Calculate the arithmetic mean.
        mean = float(np.mean(values))

        # Calculate the standard deviation.
        sd = float(np.std(values, ddof=1))

        # Calculate the sample size.
        n = len(values)

        #Save the results in a dictionary.
        results.append({
            "Panel": sheet_name,
            "Cell population": cell_type,
            "Group": group_name,
            "N": n,
            "Mean": mean,
            "SD": sd
        })

        print(
            group_name,
            "n =", n,
            "mean =", round(mean, 3),
            "SD =", round(sd, 3)
        )

        # Create a new scientific figure.´
        fig, ax = plt.subplots(figsize=(6, 5))

        # Positions for the two groups.
        x_positions = [0, 1]

        # Show every original observation as a point.
        for x, (group_name, values) in enumerate(
            groups.items()
        ):
            ax.scatter(
                [x] * len(values),
                values,
                color="black",
                s=45,
                zorder=3
        )

        # Mean and sample standar deviation.
        mean = np.mean(values)
        sd = np.std(values, ddof=1)

        ax.errorbar(
            x,
            mean,
            yerr=sd,
            fmt="o",
            color="tab:blue",
            capsize=5,
            markersize=8,
            zorder=4
        )

        # Show group labels.
        ax.set_xticks(x_positions)
        ax.set_xticklabels(list(groups.keys()))

        # Label the axes.
        ax.set_xlabel("Experimental group")
        ax.set_ylabel(
            "GFP-positive cells (%)"
        )

        # Add a descriptive title.
        ax.set_title(
            f"{sheet_name}: GFP expression in {cell_type}"
        )

        # Add a light horizontal grid.
        ax.grid(
            axis="y", 
            alpha=0.25
            )

        # Improve spacing
        fig.tight_layout()

        # Save the resulting graph.
        filename = sheet_name.replace(". ", "_") + ".png"

        fig.savefig(
            RESULTS_DIR / filename,
            dpi=300
        )

        #Close the figure to free memory.
        plt.close(fig)

        #Convert the results list into a table.
        summary = pd.DataFrame(results)

        # Create a path for the output CSV.
        csv_file = RESULTS_DIR / "figure2_summary_results.csv"

        # Export the table
        summary.to_csv(
            csv_file,
            index=False,
            encoding="utf-8-sig"
        )

        #Display the complete summary.
        print("\nFINAL SUMMARY")
        print(summary.to_string(index=False))

        print("\nFINAL SUMMARY")
        print("ANALYSIS COMPLETE")
