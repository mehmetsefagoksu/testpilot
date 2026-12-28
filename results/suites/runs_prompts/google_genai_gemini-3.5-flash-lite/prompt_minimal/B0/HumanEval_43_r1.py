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


def test_multiple_zeros():
    # Two zeros at different indices should sum to zero
    assert pairs_sum_to_zero([0, 1, 2, 0]) is True


def test_negative_and_positive_numbers():
    assert pairs_sum_to_zero([-10, 2, 5, 10]) is True
