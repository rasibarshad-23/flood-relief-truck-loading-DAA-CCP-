
import argparse
import csv
import random
import statistics
import sys
import time
from pathlib import Path

# =========================================================
# PROJECT ROOT CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# =========================================================
# ALGORITHM IMPORTS
# =========================================================

from algorithms.greedy import greedy_loading
from algorithms.dynamic_programming import dynamic_programming_loading
from algorithms.brute_force import brute_force_loading
from analysis.validation import validate_against_brute_force


# =========================================================
# CONFIGURATION
# =========================================================

DEFAULT_SIZES = (8, 12, 16, 100, 1000, 10000)

BRUTE_FORCE_MAX_ITEMS = 16

CASE_TYPES = (
    "best_case",
    "average_case",
    "worst_case",
)


# =========================================================
# DATASET GENERATION
# =========================================================

def generate_dataset(size, seed=42):

    rng = random.Random(seed + size)

    return [
        {
            "name": f"Relief Item {i + 1}",
            "weight": rng.randint(1, 20),
            "value": rng.randint(10, 100),
        }
        for i in range(size)
    ]


# =========================================================
# TEST CASE ARRANGEMENT
# =========================================================

def arrange_case(items, case_type, seed=42):

    copied = list(items)

    ratio = lambda item: item["value"] / item["weight"]

    if case_type == "best_case":

        return sorted(
            copied,
            key=ratio,
            reverse=True
        )

    if case_type == "average_case":

        random.Random(seed).shuffle(copied)

        return copied

    if case_type == "worst_case":

        ordered = sorted(
            copied,
            key=ratio,
            reverse=True
        )

        result = []

        left = 0
        right = len(ordered) - 1

        while left <= right:

            result.append(ordered[left])
            left += 1

            if left <= right:

                result.append(ordered[right])
                right -= 1

        return result

    raise ValueError(
        f"Unknown case type: {case_type}"
    )


# =========================================================
# ALGORITHM MEASUREMENT
# =========================================================

def measure_algorithm(
    algorithm,
    items,
    capacity,
    repeats
):

    timings = []

    result = None

    for _ in range(repeats):

        start = time.perf_counter()

        result = algorithm(
            items,
            capacity
        )

        elapsed = (
            time.perf_counter() - start
        ) * 1000

        timings.append(elapsed)

    median_time = statistics.median(timings)

    return result, round(median_time, 4)


# =========================================================
# BENCHMARK EXECUTION
# =========================================================

def benchmark_algorithms(
    sizes=DEFAULT_SIZES,
    capacity=100,
    repeats=3,
    seed=42,
    brute_force_max_items=BRUTE_FORCE_MAX_ITEMS
):

    if repeats < 1:

        raise ValueError(
            "Repeats must be at least 1."
        )

    if capacity < 0:

        raise ValueError(
            "Capacity cannot be negative."
        )

    if not 0 <= brute_force_max_items <= BRUTE_FORCE_MAX_ITEMS:

        raise ValueError(
            f"Brute Force limit must be between 0 and "
            f"{BRUTE_FORCE_MAX_ITEMS}."
        )

    rows = []

    algorithms = [
        ("Greedy", greedy_loading),
        (
            "Dynamic Programming",
            dynamic_programming_loading
        ),
    ]

    for size in sizes:

        if size < 0:

            raise ValueError(
                "Input sizes cannot be negative."
            )

        base_items = generate_dataset(
            size,
            seed
        )

        for case_index, case_type in enumerate(CASE_TYPES):

            items = arrange_case(
                base_items,
                case_type,
                seed + case_index
            )

            active_algorithms = list(algorithms)

            # Brute Force is restricted to small datasets.
            if size <= brute_force_max_items:

                active_algorithms.append(
                    ("Brute Force", brute_force_loading)
                )

            for algorithm_name, algorithm in active_algorithms:

                result, execution_time = measure_algorithm(
                    algorithm,
                    items,
                    capacity,
                    repeats
                )

                rows.append({

                    "algorithm": algorithm_name,

                    "case_type": case_type,

                    "input_size": size,

                    "capacity": capacity,

                    "execution_time_ms": execution_time,

                    "operation_count": result["operation_count"],

                    "total_weight": result["total_weight"],

                    "total_value": result["total_value"],

                    "repeats": repeats,

                    "timing_statistic": "median",

                })

    return rows


# =========================================================
# CSV EXPORT
# =========================================================

def save_results(rows):

    output = (
        PROJECT_ROOT
        / "data"
        / "results"
        / "benchmark_results.csv"
    )

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if not rows:

        raise ValueError(
            "No benchmark results were generated."
        )

    with output.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()

        writer.writerows(rows)

    return output


# =========================================================
# MAIN FUNCTION
# =========================================================

def main():

    parser = argparse.ArgumentParser(
        description="ReliefOps empirical algorithm benchmark."
    )

    parser.add_argument(
        "--sizes",
        nargs="+",
        type=int,
        default=list(DEFAULT_SIZES)
    )

    parser.add_argument(
        "--capacity",
        type=int,
        default=100
    )

    parser.add_argument(
        "--repeats",
        type=int,
        default=3
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42
    )

    parser.add_argument(
        "--brute-force-max-items",
        type=int,
        default=BRUTE_FORCE_MAX_ITEMS
    )

    args = parser.parse_args()

    print("\n" + "=" * 65)
    print("RELIEFOPS - FLOOD RELIEF ALGORITHM BENCHMARK")
    print("=" * 65)

    print("\nRunning benchmarks...")

    rows = benchmark_algorithms(

        sizes=args.sizes,

        capacity=args.capacity,

        repeats=args.repeats,

        seed=args.seed,

        brute_force_max_items=args.brute_force_max_items

    )

    output = save_results(rows)

    # Validate Dynamic Programming and Greedy against
    # the exact Brute Force baseline on small test cases.
    validation = validate_against_brute_force(
        50,
        16,
        args.seed
    )

    print("\nBrute Force Validation:")
    print(validation)

    print("\nBenchmark Results Saved:")
    print(output)

    print(
        "\nTiming Statistic: Median of",
        args.repeats,
        "runs"
    )

    print(
        "\nBrute Force Maximum Input Size:",
        args.brute_force_max_items
    )

    print("\n" + "-" * 65)

    for row in rows:

        print(

            f'{row["algorithm"]:<22} '

            f'{row["case_type"]:<12} '

            f'n={row["input_size"]:<6} '

            f'W={row["capacity"]:<5} '

            f'time={row["execution_time_ms"]:.4f} ms '

            f'operations={row["operation_count"]:,} '

            f'value={row["total_value"]}'

        )

    print("-" * 65)

    print("\nTotal Benchmark Records:", len(rows))

    print("\nBenchmark Completed Successfully!")


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":

    main()
