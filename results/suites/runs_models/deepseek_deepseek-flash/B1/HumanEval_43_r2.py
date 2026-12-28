from solution import *


def test_docstring_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element_variants():
    assert pairs_sum_to_zero([0]) is False
    assert pairs_sum_to_zero([5]) is False
    assert pairs_sum_to_zero([-5]) is False


def test_simple_pair():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([1, 1]) is False
    assert pairs_sum_to_zero([-1, -1]) is False


def test_zeros_only():
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([0, 0, 0]) is True
    assert pairs_sum_to_zero([0, 1]) is False
    assert pairs_sum_to_zero([1, 0]) is False


def test_pair_at_end_of_list():
    assert pairs_sum_to_zero([1, 2, 3, -3]) is True
    assert pairs_sum_to_zero([-4, 1, 2, 4]) is True
    assert pairs_sum_to_zero([5, 4, 3, 2, 1, -1]) is True


def test_pair_requires_two_elements():
    # a single 0 must not match itself
    assert pairs_sum_to_zero([3, 0]) is False
    assert pairs_sum_to_zero([0, 3]) is False


def test_no_pair_with_large_values():
    assert pairs_sum_to_zero([1000, 2000, 3000]) is False
    assert pairs_sum_to_zero([1000, -2000, 3000]) is False
    assert pairs_sum_to_zero([1000, -1000, 3000]) is True


def test_duplicates_and_negatives():
    assert pairs_sum_to_zero([2, 2, -2]) is True
    assert pairs_sum_to_zero([2, 2, 2]) is False
    assert pairs_sum_to_zero([-2, -2, 2]) is True
    assert pairs_sum_to_zero([-2, -2]) is False


def test_longer_lists():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) is False
    assert pairs_sum_to_zero([1, 2, 3, 4, 5, 6, 7, 8, 9, -9]) is True
    assert pairs_sum_to_zero([0, 1, 2, 3, -2]) is True


def test_return_type_is_bool():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([1, 2]) is False
