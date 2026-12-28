import pytest
from solution import pairs_sum_to_zero


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element():
    assert pairs_sum_to_zero([1]) is False
    assert pairs_sum_to_zero([0]) is False


def test_no_pairs_sum_to_zero():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_pairs_sum_to_zero_true():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([0, 0]) is True


def test_duplicate_elements_not_distinct_indices():
    # If the list is [0], the loop wouldn't find distinct elements.
    # What about [5, 5] where there is no -5?
    assert pairs_sum_to_zero([5, 5]) is False
    # But if there are multiple zeros at different indices:
    assert pairs_sum_to_zero([0, 0, 1]) is True
