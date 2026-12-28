from solution import *


def test_examples_from_docstring():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element():
    assert pairs_sum_to_zero([0]) is False
    assert pairs_sum_to_zero([5]) is False
    assert pairs_sum_to_zero([-5]) is False


def test_two_elements():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([1, 1]) is False
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([0, 1]) is False
    assert pairs_sum_to_zero([2, -3]) is False


def test_pair_adjacent():
    assert pairs_sum_to_zero([1, -1, 2, 3]) is True


def test_pair_not_adjacent():
    assert pairs_sum_to_zero([1, 2, 3, -1]) is True
    assert pairs_sum_to_zero([5, 1, 2, 3, -5]) is True


def test_pair_at_end():
    assert pairs_sum_to_zero([1, 2, 3, 4, -4]) is True


def test_no_pairs_positive():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_no_pairs_negative():
    assert pairs_sum_to_zero([-1, -2, -3, -4]) is False


def test_multiple_zeros():
    assert pairs_sum_to_zero([0, 0, 1]) is True
    assert pairs_sum_to_zero([1, 0, 0, 2]) is True


def test_zero_without_other_zero():
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False
    assert pairs_sum_to_zero([0, -1, -2]) is False


def test_distinct_elements_requirement():
    # A single zero must not pair with itself
    assert pairs_sum_to_zero([0]) is False
    # Same value used twice is not allowed: need distinct indices
    assert pairs_sum_to_zero([3, 1, 5]) is False


def test_duplicate_values_no_zero_sum():
    assert pairs_sum_to_zero([2, 2, 2]) is False
    assert pairs_sum_to_zero([-3, -3]) is False


def test_duplicate_values_with_zero_sum():
    assert pairs_sum_to_zero([2, 2, -2]) is True


def test_larger_list_with_pair():
    lst = list(range(1, 51)) + [-37]
    assert pairs_sum_to_zero(lst) is True


def test_larger_list_without_pair():
    lst = list(range(1, 51))
    assert pairs_sum_to_zero(lst) is False


def test_early_return_behavior():
    # Pair appears early; function should still return True
    assert pairs_sum_to_zero([-10, 10, 1, 2, 3]) is True
    # Pair appears late
    assert pairs_sum_to_zero([1, 2, 3, 4, 5, 6, -6]) is True
