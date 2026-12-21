
def dynamic_programming_loading(items, capacity):
    """
    Solve the 0/1 Knapsack problem using Dynamic Programming.

    Each item can either be selected completely or not selected.

    Returns selected items, total weight, and total value.
    """

    if capacity < 0:
        raise ValueError("Truck capacity cannot be negative.")

    for item in items:
        if item["weight"] <= 0:
            raise ValueError("Item weight must be greater than zero.")
        if item["value"] < 0:
            raise ValueError("Item value cannot be negative.")

    n = len(items)

    # Create DP table
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Build the table
    for i in range(1, n + 1):
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]

        for current_capacity in range(capacity + 1):

            # Do not select the current item
            dp[i][current_capacity] = dp[i - 1][current_capacity]

            # Select the item if capacity allows
            if weight <= current_capacity:
                dp[i][current_capacity] = max(
                    dp[i][current_capacity],
                    value + dp[i - 1][current_capacity - weight]
                )

    # Backtrack to find selected items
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
        "total_value": total_value
    }
