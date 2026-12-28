from solution import *


def test_docstring_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_empty_and_single_element():
    assert pairs_sum_to_zero([]) is False
    assert pairs_sum_to_zero([0]) is False
    assert pairs_sum_to_zero([5]) is False
    assert pairs_sum_to_zero([-5]) is False


def test_simple_pairs():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([5, 5, -5]) is True
    assert pairs_sum_to_zero([-5, 5, 5]) is True


def test_no_pairs_with_zeros():
    # A single zero cannot pair with itself
    assert pairs_sum_to_zero([0, 1, 2]) is False
    assert pairs_sum_to_zero([0, 1, -2, 3]) is False
    assert pairs_sum_to_zero([0, 5, -5 + 1]) is False


def test_distinct_elements_not_same_index():
    # The value at index 0 must be paired with a distinct index
    assert pairs_sum_to_zero([3]) is False
    assert pairs_sum_to_zero([3, 3]) is False
    assert pairs_sum_to_zero([3, 3, 3]) is False
    assert pairs_sum_to_zero([-4, -4, -4]) is False


def test_negatives_and_positives_mixed():
    assert pairs_sum_to_zero([1, 2, 3, -3]) is True
    assert pairs_sum_to_zero([10, 20, 30, 40, -40]) is True
    assert pairs_sum_to_zero([-1, -2, -3, 4]) is False
    assert pairs_sum_to_zero([100, -99]) is False
    assert pairs_sum_to_zero([100, -100]) is True


def test_pair_found_at_end():
    assert pairs_sum_to_zero([1, 2, 3, 4, -4]) is True
    assert pairs_sum_to_zero([1, 2, 3, 4, -1]) is True
    assert pairs_sum_to_zero([1, 2, 3, 4, -3]) is True


def test_all_zeros():
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([0, 0, 0]) is True
    assert pairs_sum_to_zero([0, 0, 0, 0]) is True


def test_return_type_is_bool():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([1, 1]) is False
