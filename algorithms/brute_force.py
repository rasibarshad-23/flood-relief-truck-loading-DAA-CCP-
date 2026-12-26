def brute_force_loading(items, capacity):
    # Exact 0/1 Knapsack baseline. O(2^n) time and O(n) recursion space.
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

    best_value = 0
    best_weight = 0
    best_selection = []
    operation_count = 0
    selected = []

    def search(index, current_weight, current_value):
        nonlocal best_value, best_weight, best_selection, operation_count
        operation_count += 1
        if index == len(items):
            if current_value > best_value:
                best_value = current_value
                best_weight = current_weight
                best_selection = selected.copy()
            return
        search(index + 1, current_weight, current_value)
        item = items[index]
        next_weight = current_weight + item["weight"]
        if next_weight <= capacity:
            selected.append(item)
            search(index + 1, next_weight, current_value + item["value"])
            selected.pop()

    search(0, 0, 0)
    return {
        "selected_items": best_selection,
        "total_weight": best_weight,
        "total_value": best_value,
        "operation_count": operation_count
    }
