
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def generate_graphs():
    """Generate performance graphs from benchmark results."""

    results_file = Path("data/results/benchmark_results.csv")
    output_dir = Path("assets")
    output_dir.mkdir(exist_ok=True)

    if not results_file.exists():
        raise FileNotFoundError("Benchmark CSV file not found.")

    df = pd.read_csv(results_file)

    # Separate algorithm results
    greedy = df[df["algorithm"] == "Greedy"]
    dp = df[df["algorithm"] == "Dynamic Programming"]

    # Graph 1: Execution Time
    plt.figure(figsize=(10, 6))

    plt.plot(
        greedy["input_size"],
        greedy["execution_time_ms"],
        marker="o",
        label="Greedy"
    )

    plt.plot(
        dp["input_size"],
        dp["execution_time_ms"],
        marker="o",
        label="Dynamic Programming"
    )

    plt.title("Execution Time vs Input Size")
    plt.xlabel("Number of Items")
    plt.ylabel("Execution Time (ms)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_dir / "execution_time.png", dpi=300)
    plt.close()

    # Graph 2: Operation Counts
    plt.figure(figsize=(10, 6))

    plt.plot(
        greedy["input_size"],
        greedy["operation_count"],
        marker="o",
        label="Greedy"
    )

    plt.plot(
        dp["input_size"],
        dp["operation_count"],
        marker="o",
        label="Dynamic Programming"
    )

    plt.title("Recorded Operation Counts vs Input Size")
    plt.xlabel("Number of Items")
    plt.ylabel("Recorded Operations")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_dir / "operation_counts.png", dpi=300)
    plt.close()

    # Graph 3: Solution Value
    plt.figure(figsize=(10, 6))

    plt.plot(
        greedy["input_size"],
        greedy["total_value"],
        marker="o",
        label="Greedy"
    )

    plt.plot(
        dp["input_size"],
        dp["total_value"],
        marker="o",
        label="Dynamic Programming"
    )

    plt.title("Solution Value vs Input Size")
    plt.xlabel("Number of Items")
    plt.ylabel("Total Relief Value")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_dir / "solution_value.png", dpi=300)
    plt.close()

    print("All performance graphs generated successfully.")

    print("\nSaved graphs:")
    print("assets/execution_time.png")
    print("assets/operation_counts.png")
    print("assets/solution_value.png")


if __name__ == "__main__":
    generate_graphs()
