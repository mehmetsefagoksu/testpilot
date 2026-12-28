from solution import *


def test_docstring_examples():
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


def test_simple_pairs():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([0, 0]) is True


def test_pair_at_end():
    assert pairs_sum_to_zero([1, 2, 3, -3]) is True
    assert pairs_sum_to_zero([5, 6, 7, -5]) is True


def test_pair_at_start():
    assert pairs_sum_to_zero([-4, 4, 6, 7]) is True


def test_no_pairs_with_zeros():
    # single zero cannot pair with itself
    assert pairs_sum_to_zero([0]) is False
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False
    assert pairs_sum_to_zero([0, -1, -2]) is False
    # zero paired with non-zero
    assert pairs_sum_to_zero([0, 0, 1]) is True


def test_duplicates_same_sign():
    assert pairs_sum_to_zero([2, 2, 2]) is False
    assert pairs_sum_to_zero([-3, -3]) is False


def test_negative_numbers():
    assert pairs_sum_to_zero([-1, -2, -3, 3]) is True
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_larger_list_true():
    assert pairs_sum_to_zero([10, 20, 30, 40, -40]) is True
    assert pairs_sum_to_zero([-10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) is True


def test_larger_list_false():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5]) is False
    assert pairs_sum_to_zero([-1, 2, 3, 4, 5]) is False


def test_returns_bool():
    assert isinstance(pairs_sum_to_zero([1, -1]), bool)
    assert isinstance(pairs_sum_to_zero([1, 2]), bool)
