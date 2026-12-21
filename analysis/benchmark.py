
import random
import time
import statistics

from algorithms.greedy import greedy_loading
from algorithms.dynamic_programming import dynamic_programming_loading


def generate_dataset(size, seed=42):
    """Generate a reproducible dataset for both algorithms."""

    rng = random.Random(seed)

    items = []

    for i in range(size):
        items.append({
            "name": f"Relief Item {i + 1}",
            "weight": rng.randint(1, 20),
            "value": rng.randint(10, 100)
        })

    return items


def benchmark_algorithms(sizes, repeats=3):
    """
    Benchmark Greedy and Dynamic Programming.

    Execution time is measured in milliseconds.
    Operation counts use each algorithm's defined counting method.
    """

    if repeats < 1:
        raise ValueError("Repeats must be at least 1.")

    results = []

    for size in sizes:

        if size < 0:
            raise ValueError("Input size cannot be negative.")

        items = generate_dataset(size)
        capacity = size * 10

        algorithms = {
            "Greedy": greedy_loading,
            "Dynamic Programming": dynamic_programming_loading
        }

        for algorithm_name, algorithm in algorithms.items():

            execution_times = []
            final_result = None

            for _ in range(repeats):

                start_time = time.perf_counter()

                result = algorithm(items, capacity)

                end_time = time.perf_counter()

                execution_times.append(
                    (end_time - start_time) * 1000
                )

                final_result = result

            results.append({
                "algorithm": algorithm_name,
                "input_size": size,
                "capacity": capacity,
                "execution_time_ms": round(
                    statistics.median(execution_times), 4
                ),
                "operation_count": final_result["operation_count"],
                "total_weight": final_result["total_weight"],
                "total_value": final_result["total_value"]
            })

    return results

if __name__ == "__main__":
    import csv
    from pathlib import Path

    input_sizes = [10, 20, 40, 60, 80, 100]

    results = benchmark_algorithms(
        sizes=input_sizes,
        repeats=3
    )

    output_file = Path("data/results/benchmark_results.csv")

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nBENCHMARK RESULTS")
    print("-" * 75)

    for result in results:
        print(
            f'{result["algorithm"]:<22} '
            f'Input: {result["input_size"]:<4} '
            f'Time: {result["execution_time_ms"]:<10} ms '
            f'Operations: {result["operation_count"]}'
        )

    print("\nResults saved to:", output_file)
