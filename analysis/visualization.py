
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# =========================================================
# PROJECT ROOT
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# =========================================================
# ALGORITHM ORDER
# =========================================================

ALGORITHM_ORDER = [
    "Greedy",
    "Dynamic Programming",
    "Brute Force",
]


# =========================================================
# GRAPH GENERATION
# =========================================================

def generate_graphs():

    results_file = (
        PROJECT_ROOT
        / "data"
        / "results"
        / "benchmark_results.csv"
    )

    output_dir = PROJECT_ROOT / "assets"

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    if not results_file.exists():

        raise FileNotFoundError(
            "Benchmark CSV file not found. "
            "Run analysis/benchmark.py first."
        )

    df = pd.read_csv(results_file)

    required = {
        "algorithm",
        "input_size",
        "execution_time_ms",
        "operation_count",
        "total_value",
    }

    missing = required - set(df.columns)

    if missing:

        raise ValueError(
            "Benchmark CSV missing columns: "
            + ", ".join(sorted(missing))
        )

    if "case_type" not in df.columns:

        df["case_type"] = "legacy"

    present_algorithms = [

        algorithm

        for algorithm in ALGORITHM_ORDER

        if algorithm in set(df["algorithm"].dropna())

    ]

    other_algorithms = sorted(

        set(df["algorithm"].dropna())
        - set(present_algorithms)

    )

    present_algorithms.extend(other_algorithms)

    metrics = [

        (
            "execution_time_ms",
            "Execution Time vs Input Size",
            "Execution Time (ms)",
            "execution_time.png",
        ),

        (
            "operation_count",
            "Recorded Operations vs Input Size",
            "Recorded Operations",
            "operation_counts.png",
        ),

        (
            "total_value",
            "Solution Value vs Input Size",
            "Total Relief Value",
            "solution_value.png",
        ),

    ]

    # =====================================================
    # GENERATE EACH GRAPH
    # =====================================================

    for column, title, ylabel, filename in metrics:

        fig, ax = plt.subplots(
            figsize=(11, 6.5)
        )

        for algorithm in present_algorithms:

            subset = df[
                df["algorithm"] == algorithm
            ]

            for case_type in sorted(
                subset["case_type"].dropna().unique()
            ):

                line = subset[
                    subset["case_type"] == case_type
                ].sort_values("input_size")

                if line.empty:
                    continue

                label = (
                    f"{algorithm} · "
                    f"{case_type.replace('_', ' ')}"
                )

                ax.plot(

                    line["input_size"],

                    line[column],

                    marker="o",

                    linewidth=2,

                    label=label,

                )

        ax.set_title(
            title,
            fontsize=14,
            fontweight="bold"
        )

        ax.set_xlabel(
            "Number of Items (n)"
        )

        ax.set_ylabel(ylabel)

        ax.grid(
            True,
            alpha=0.25
        )

        ax.legend(
            fontsize=8,
            ncol=2
        )

        ax.set_xscale("log")

        # Log scale helps compare very different execution times
        # and operation counts.
        if (
            column != "total_value"
            and (df[column] > 0).all()
        ):

            ax.set_yscale("log")

        fig.tight_layout()

        fig.savefig(

            output_dir / filename,

            dpi=250,

            bbox_inches="tight"

        )

        plt.close(fig)

        print(
            f"Generated: assets/{filename}"
        )

    print("\nAll performance graphs generated successfully.")

    print(
        "Brute Force is included only for input sizes "
        "within the configured safe limit."
    )


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":

    generate_graphs()
