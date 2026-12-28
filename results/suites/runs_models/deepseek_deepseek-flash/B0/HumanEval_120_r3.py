import pytest
from solution import maximum


def test_example1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_example2():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_example3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_zero_returns_empty_list():
    assert maximum([1, 2, 3], 0) == []


def test_k_zero_on_single_element():
    assert maximum([5], 0) == []


def test_k_zero_on_negative_only_array():
    assert maximum([-5, -1, -100], 0) == []


def test_k_equals_length_returns_sorted_copies():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_k_equals_length_with_negatives():
    assert maximum([-1, -5, 0, 4], 4) == [-5, -1, 0, 4]


def test_all_negative_values():
    assert maximum([-10, -20, -30, -5], 2) == [-10, -5]


def test_all_equal_values():
    assert maximum([7, 7, 7, 7], 3) == [7, 7, 7]


def test_duplicates_at_boundary():
    assert maximum([1, 1, 2, 2, 3, 3], 2) == [3, 3]


def test_result_is_sorted_preselected_top_k():
    assert maximum([5, 1, 9, 9, 4, 2, 8], 3) == [8, 9, 9]


def test_single_element_k_one():
    assert maximum([42], 1) == [42]


def test_single_element_negative_k_one():
    assert maximum([-42], 1) == [-42]


def test_single_element_zero_k_zero():
    assert maximum([0], 0) == []


def test_k_one_returns_maximum():
    assert maximum([-1000, 0, 1000, 500], 1) == [1000]


def test_boundary_values():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_zeros_and_negatives():
    assert maximum([0, -1, -2, 0], 3) == [-1, 0, 0]


def test_sorted_descending_input():
    assert maximum([6, 5, 4, 3, 2, 1], 3) == [4, 5, 6]


def test_sorted_ascending_input():
    assert maximum([1, 2, 3, 4, 5, 6], 3) == [4, 5, 6]


def test_k_is_less_than_length_by_one():
    assert maximum([10, 20, 30, 40], 3) == [20, 30, 40]


def test_large_k_with_duplicates_and_negatives():
    arr = [-7, -7, 0, 3, 3, 8, 8, 12]
    assert maximum(arr, 5) == [-7, 0, 3, 3, 8]


def test_k_zero_does_not_raise():
    # Exercises the early-return branch
    result = maximum([-1, 2, -3], 0)
    assert result == []
    assert isinstance(result, list)
