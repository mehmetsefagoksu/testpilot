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


def test_two_element_zeros():
    assert pairs_sum_to_zero([0, 0]) is True


def test_two_element_summing_to_zero():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-1, 1]) is True


def test_two_element_not_summing_to_zero():
    assert pairs_sum_to_zero([1, 2]) is False
    assert pairs_sum_to_zero([-1, -1]) is False


def test_only_one_zero_no_pair():
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False


def test_first_and_last_pair():
    assert pairs_sum_to_zero([5, 1, 2, 3, -5]) is True


def test_adjacent_pair():
    assert pairs_sum_to_zero([1, 2, -2, 4]) is True


def test_all_positive():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_all_negative():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_multiple_zeros():
    assert pairs_sum_to_zero([0, 0, 0]) is True


def test_repeated_values_no_zero_pair():
    assert pairs_sum_to_zero([3, 3, 3]) is False


def test_mixed_signs_no_zero_pair():
    assert pairs_sum_to_zero([-3, -1, 0, 2, 5, 9]) is False


def test_return_type_is_bool():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([2, 2]) is False


def test_large_pair_early_return():
    assert pairs_sum_to_zero([-1000000, 1000000, 1, 2, 3]) is True
