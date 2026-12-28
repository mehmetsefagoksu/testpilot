from solution import *


def test_docstring_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_two_element_pairs():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([1, 1]) is False
    assert pairs_sum_to_zero([0, 0]) is True


def test_single_zero_is_false():
    assert pairs_sum_to_zero([0]) is False


def test_zero_needs_another_zero():
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False
    assert pairs_sum_to_zero([0, 5, 0]) is True


def test_pair_at_the_end():
    assert pairs_sum_to_zero([1, 2, 3, -3]) is True
    assert pairs_sum_to_zero([-4, 1, 2, 4]) is True


def test_nested_branch_all_checked():
    # sum-zero pair exists only for the last, deepest combination
    assert pairs_sum_to_zero([10, 20, 30, -30]) is True
    # no pair sums to zero at all
    assert pairs_sum_to_zero([10, 20, 30, 40]) is False


def test_negatives_only():
    assert pairs_sum_to_zero([-1, -2, -3]) is False
    assert pairs_sum_to_zero([-5, -5, -5]) is False


def test_duplicate_positive_no_zero_sum():
    assert pairs_sum_to_zero([2, 2, 2, 2]) is False


def test_larger_list():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5, 6, -6]) is True
    assert pairs_sum_to_zero([1, 2, 3, 4, 5, 6, 7]) is False
