import pytest
from solution import pairs_sum_to_zero


def test_pairs_sum_to_zero_false_examples():
    # Examples from docstring that should return False
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([1]) is False


def test_pairs_sum_to_zero_true_examples():
    # Example from docstring that should return True
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_pairs_sum_to_zero_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_pairs_sum_to_zero_simple_pair():
    assert pairs_sum_to_zero([-1, 1]) is True


def test_pairs_sum_to_zero_multiple_zeros():
    # Two zeros at different indices should sum to zero (0 + 0 == 0)
    assert pairs_sum_to_zero([0, 0]) is True


def test_pairs_sum_to_zero_no_duplicates_needed():
    # Distinct indices, same value (other than zero) shouldn't sum to zero unless negated
    assert pairs_sum_to_zero([5, 5]) is False
    assert pairs_sum_to_zero([-5, 5]) is True
