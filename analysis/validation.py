import random
from algorithms.brute_force import brute_force_loading
from algorithms.dynamic_programming import dynamic_programming_loading


def validate_against_brute_force(cases=50, max_items=16, seed=42):
    if cases < 1:
        raise ValueError("cases must be at least 1.")
    if max_items < 0 or max_items > 22:
        raise ValueError("max_items must be between 0 and 22.")
    rng = random.Random(seed)
    for case_number in range(1, cases + 1):
        count = rng.randint(0, max_items)
        items = [
            {
                "name": f"Validation item {i + 1}",
                "weight": rng.randint(1, 20),
                "value": rng.randint(0, 100)
            }
            for i in range(count)
        ]
        capacity = rng.randint(0, 100)
        dp = dynamic_programming_loading(items, capacity)
        brute = brute_force_loading(items, capacity)
        if dp["total_value"] != brute["total_value"]:
            raise AssertionError(
                f"Mismatch in case {case_number}: DP={dp['total_value']}, "
                f"brute force={brute['total_value']}, n={count}, capacity={capacity}"
            )
    return {"cases_checked": cases, "max_items": max_items, "seed": seed, "status": "passed"}


if __name__ == "__main__":
    print(validate_against_brute_force())
