
def greedy_loading(items, capacity):
    """
    Select relief items using the Greedy approach.

    Each item must contain:
    - name: Item name
    - weight: Item weight
    - value: Item priority/value

    Returns selected items, total weight, and total value.
    """

    if capacity < 0:
        raise ValueError("Truck capacity cannot be negative.")

    for item in items:
        if item["weight"] <= 0:
            raise ValueError("Item weight must be greater than zero.")
        if item["value"] < 0:
            raise ValueError("Item value cannot be negative.")

    # Calculate value-to-weight ratio
    sorted_items = sorted(
        items,
        key=lambda item: item["value"] / item["weight"],
        reverse=True
    )

    selected_items = []
    total_weight = 0
    total_value = 0

    # Select items according to available capacity
    for item in sorted_items:
        if total_weight + item["weight"] <= capacity:
            selected_items.append(item)
            total_weight += item["weight"]
            total_value += item["value"]

    return {
        "selected_items": selected_items,
        "total_weight": total_weight,
        "total_value": total_value
    }
