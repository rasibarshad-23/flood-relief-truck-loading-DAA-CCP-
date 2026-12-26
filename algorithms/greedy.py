
from functools import cmp_to_key


def greedy_loading(items, capacity):
    """
    Greedy 0/1 Knapsack algorithm.

    Operation count includes sorting comparisons
    and capacity checks.
    """
    if not isinstance(capacity, int):
        raise ValueError("Truck capacity must be a whole number.")
    for item in items:
        if not isinstance(item["weight"], int) or not isinstance(item["value"], int):
            raise ValueError("Item weight and value must be whole numbers.")
    if capacity < 0:
        raise ValueError("Truck capacity cannot be negative.")

    for item in items:
        if item["weight"] <= 0:
            raise ValueError("Item weight must be greater than zero.")
        if item["value"] < 0:
            raise ValueError("Item value cannot be negative.")

    operation_count = 0

    def compare_items(a, b):
        nonlocal operation_count
        operation_count += 1

        ratio_a = a["value"] / a["weight"]
        ratio_b = b["value"] / b["weight"]

        if ratio_a > ratio_b:
            return -1
        if ratio_a < ratio_b:
            return 1
        return 0

    sorted_items = sorted(
        items,
        key=cmp_to_key(compare_items)
    )

    selected_items = []
    total_weight = 0
    total_value = 0

    for item in sorted_items:
        operation_count += 1

        if total_weight + item["weight"] <= capacity:
            selected_items.append(item)
            total_weight += item["weight"]
            total_value += item["value"]

    return {
        "selected_items": selected_items,
        "total_weight": total_weight,
        "total_value": total_value,
        "operation_count": operation_count
    }
