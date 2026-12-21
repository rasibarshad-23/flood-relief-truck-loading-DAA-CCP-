import pytest
from algorithms.brute_force import brute_force_loading
from algorithms.dynamic_programming import dynamic_programming_loading
from algorithms.greedy import greedy_loading
from analysis.validation import validate_against_brute_force


def test_brute_force_finds_exact_optimum():
    items = [
        {"name": "A", "weight": 10, "value": 60},
        {"name": "B", "weight": 5, "value": 50},
        {"name": "C", "weight": 20, "value": 80}
    ]
    result = brute_force_loading(items, 30)
    assert result["total_value"] == 140
    assert result["total_weight"] == 30


def test_greedy_counterexample_is_not_optimal():
    items = [
        {"name": "A", "weight": 10, "value": 60},
        {"name": "B", "weight": 20, "value": 100},
        {"name": "C", "weight": 30, "value": 120}
    ]
    assert greedy_loading(items, 50)["total_value"] == 160
    assert brute_force_loading(items, 50)["total_value"] == 220


def test_empty_input_and_zero_capacity():
    assert brute_force_loading([], 0)["total_value"] == 0
    items = [{"name": "A", "weight": 1, "value": 9}]
    assert brute_force_loading(items, 0)["total_value"] == 0


def test_invalid_inputs():
    with pytest.raises(ValueError):
        brute_force_loading([], -1)
    with pytest.raises(ValueError):
        brute_force_loading([{"name": "bad", "weight": 0, "value": 2}], 5)
    with pytest.raises(ValueError):
        brute_force_loading([{"name": "bad", "weight": 1, "value": -2}], 5)


def test_dp_matches_brute_force_randomized_cases():
    result = validate_against_brute_force(cases=40, max_items=15, seed=123)
    assert result["status"] == "passed"
    assert result["cases_checked"] == 40


def test_dp_and_brute_force_match_on_single_item():
    items = [{"name": "single", "weight": 3, "value": 7}]
    assert dynamic_programming_loading(items, 3)["total_value"] == brute_force_loading(items, 3)["total_value"]
