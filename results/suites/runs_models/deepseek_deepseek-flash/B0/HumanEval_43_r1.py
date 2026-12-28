import pytest

from solution import *


def test_docstring_false_1_3_5_0():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_docstring_false_1_3_minus2_1():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_docstring_false_1_2_3_7():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_docstring_true_2_4_minus5_3_5_7():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_docstring_false_single_element():
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_simple_pair():
    assert pairs_sum_to_zero([1, -1]) is True


def test_simple_pair_reversed_order():
    assert pairs_sum_to_zero([-1, 1]) is True


def test_pair_not_adjacent():
    assert pairs_sum_to_zero([5, 2, 3, -5]) is True


def test_two_zeros_sum_to_zero():
    assert pairs_sum_to_zero([0, 0]) is True


def test_single_zero_is_false():
    assert pairs_sum_to_zero([0]) is False


def test_zero_with_other_values():
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False


def test_no_zero_pair_positive_only():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_no_zero_pair_negative_only():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_repeated_elements_no_opposite():
    assert pairs_sum_to_zero([2, 2, 2]) is False


def test_repeated_elements_with_opposite():
    assert pairs_sum_to_zero([2, 2, -2]) is True


def test_negative_pair_found_at_end():
    assert pairs_sum_to_zero([10, 20, 30, 40, -40]) is True


def test_negative_pair_found_at_start():
    assert pairs_sum_to_zero([-7, 7, 100, 200]) is True


def test_large_values():
    assert pairs_sum_to_zero([1000000, -1000000]) is True


def test_pair_mixed_signs_not_zeroing():
    assert pairs_sum_to_zero([-10, 5, 3, 2]) is False


def test_multiple_pairs():
    assert pairs_sum_to_zero([-3, 3, -4, 4]) is True


def test_distinct_elements_required():
    # Only one element equal to zero, so no distinct pair sums to zero
    assert pairs_sum_to_zero([0]) is False


def test_element_and_its_own_negative_from_different_positions():
    # A value plus itself is not zero unless it is zero; two zeros are distinct positions
    assert pairs_sum_to_zero([0, 5, 0]) is True


def test_two_element_input_no_pair():
    assert pairs_sum_to_zero([1, 2]) is False


def test_two_element_input_pair():
    assert pairs_sum_to_zero([-2, 2]) is True


def test_long_list_no_pairs():
    assert pairs_sum_to_zero(list(range(1, 101))) is False


def test_long_list_with_pair():
    assert pairs_sum_to_zero(list(range(1, 101)) + [-50]) is True
