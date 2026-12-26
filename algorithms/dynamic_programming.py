
def dynamic_programming_loading(items, capacity):
    """
    Solve 0/1 Knapsack using Dynamic Programming.

    Operation count represents the number of DP states evaluated.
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

    n = len(items)

    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    operation_count = 0

    # Build DP table
    for i in range(1, n + 1):
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]

        for current_capacity in range(capacity + 1):

            operation_count += 1

            dp[i][current_capacity] = dp[i - 1][current_capacity]

            if weight <= current_capacity:
                dp[i][current_capacity] = max(
                    dp[i][current_capacity],
                    value + dp[i - 1][current_capacity - weight]
                )

    # Backtrack to identify selected items
    selected_items = []
    current_capacity = capacity

    for i in range(n, 0, -1):
        if dp[i][current_capacity] != dp[i - 1][current_capacity]:
            selected_items.append(items[i - 1])
            current_capacity -= items[i - 1]["weight"]

    selected_items.reverse()

    total_weight = sum(item["weight"] for item in selected_items)
    total_value = sum(item["value"] for item in selected_items)

    return {
        "selected_items": selected_items,
        "total_weight": total_weight,
        "total_value": total_value,
        "operation_count": operation_count
    }
