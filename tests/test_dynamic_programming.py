
import pytest
from algorithms.dynamic_programming import dynamic_programming_loading


def test_optimal_loading():
    items = [
        {"name": "Food", "weight": 10, "value": 60},
        {"name": "Medical Kits", "weight": 5, "value": 50},
        {"name": "Blankets", "weight": 20, "value": 80},
    ]

    result = dynamic_programming_loading(items, 30)

    assert result["total_weight"] == 30
    assert result["total_value"] == 140
    assert len(result["selected_items"]) == 2


def test_empty_items():
    result = dynamic_programming_loading([], 50)

    assert result["selected_items"] == []
    assert result["total_weight"] == 0
    assert result["total_value"] == 0


def test_zero_capacity():
    items = [
        {"name": "Food", "weight": 10, "value": 60}
    ]

    result = dynamic_programming_loading(items, 0)

    assert result["selected_items"] == []
    assert result["total_weight"] == 0


def test_item_exceeding_capacity():
    items = [
        {"name": "Water", "weight": 60, "value": 100},
        {"name": "Food", "weight": 10, "value": 40},
    ]

    result = dynamic_programming_loading(items, 20)

    assert len(result["selected_items"]) == 1
    assert result["selected_items"][0]["name"] == "Food"


def test_negative_capacity():
    with pytest.raises(ValueError):
        dynamic_programming_loading([], -10)


def test_invalid_item_weight():
    items = [
        {"name": "Food", "weight": 0, "value": 50}
    ]

    with pytest.raises(ValueError):
        dynamic_programming_loading(items, 50)


def test_negative_item_value():
    items = [
        {"name": "Food", "weight": 10, "value": -5}
    ]

    with pytest.raises(ValueError):
        dynamic_programming_loading(items, 50)

def test_decimal_weight():
    with pytest.raises(ValueError):
        dynamic_programming_loading([{"name": "Food", "weight": 2.5, "value": 50}], 50)


def test_decimal_capacity():
    with pytest.raises(ValueError):
        dynamic_programming_loading([], 10.5)
