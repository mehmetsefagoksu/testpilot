from solution import *


def test_docstring_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element_zero():
    assert pairs_sum_to_zero([0]) is False


def test_single_element_nonzero():
    assert pairs_sum_to_zero([5]) is False
    assert pairs_sum_to_zero([-5]) is False


def test_two_elements_opposite():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([5, -5]) is True


def test_two_elements_same_sum_not_zero():
    assert pairs_sum_to_zero([1, 2]) is False
    assert pairs_sum_to_zero([-1, -2]) is False
    assert pairs_sum_to_zero([0, 0]) is True


def test_zeros_only():
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([0, 0, 0]) is True
    assert pairs_sum_to_zero([0, 1, 2]) is False


def test_all_positive():
    assert pairs_sum_to_zero([1, 2, 3, 4]) is False
    assert pairs_sum_to_zero([1, 10, 100]) is False


def test_all_negative():
    assert pairs_sum_to_zero([-1, -2, -3, -4]) is False


def test_pair_at_end():
    assert pairs_sum_to_zero([1, 2, 3, 4, -4]) is True
    assert pairs_sum_to_zero([8, 1, 2, 3, -8]) is True


def test_pair_at_start():
    assert pairs_sum_to_zero([7, -7, 1, 2, 3]) is True


def test_adjacent_pair():
    assert pairs_sum_to_zero([3, -3]) is True
    assert pairs_sum_to_zero([9, 3, -3, 1]) is True


def test_no_pair_mixed_signs():
    assert pairs_sum_to_zero([1, 2, 3, -2]) is True
    assert pairs_sum_to_zero([1, 2, 3, -4]) is False
    assert pairs_sum_to_zero([-1, 2, 3, 4]) is False


def test_duplicates_not_cancelling():
    assert pairs_sum_to_zero([1, 1, 1]) is False
    assert pairs_sum_to_zero([-2, -2]) is False
    assert pairs_sum_to_zero([2, 2, 2, -3]) is False


def test_large_values():
    assert pairs_sum_to_zero([10**9, -(10**9)]) is True
    assert pairs_sum_to_zero([10**9, 10**9 - 1]) is False


def test_single_zero_with_other_values():
    assert pairs_sum_to_zero([0, 1]) is False
    assert pairs_sum_to_zero([0, -1]) is False
    assert pairs_sum_to_zero([0, 5, 7]) is False
