import pytest
from solution import maximum


def test_example_1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_example_2():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_example_3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_zero_returns_empty_list():
    assert maximum([5, 3, 1], 0) == []


def test_k_zero_on_single_element():
    assert maximum([7], 0) == []


def test_k_equals_length_returns_all_sorted():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_single_element_k_one():
    assert maximum([42], 1) == [42]


def test_all_negative_returns_least_negative():
    assert maximum([-5, -1, -3, -2], 2) == [-2, -1]


def test_all_negative_full():
    assert maximum([-5, -1, -3, -2], 4) == [-5, -3, -2, -1]


def test_duplicates_with_more_than_k():
    assert maximum([1, 1, 1, 2, 2], 3) == [1, 2, 2]


def test_duplicates_all_same():
    assert maximum([7, 7, 7, 7], 2) == [7, 7]


def test_zeros():
    assert maximum([0, 0, 0], 2) == [0, 0]


def test_mixed_zeros_and_values():
    assert maximum([0, -1, 1, 0], 3) == [-1, 0, 1]


def test_boundary_values():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_boundary_values_full():
    assert maximum([-1000, 1000, 0], 3) == [-1000, 0, 1000]


def test_k_one_returns_max():
    assert maximum([5, 1, 9, 3], 1) == [9]


def test_k_one_with_negative_max():
    assert maximum([-5, -1, -9, -3], 1) == [-1]


def test_k_equals_length_minus_one():
    assert maximum([10, 20, 30, 40], 3) == [20, 30, 40]


def test_large_input_sorted_result():
    arr = list(range(1000))
    assert maximum(arr, 3) == [997, 998, 999]


def test_large_input_full():
    arr = list(range(1000))
    result = maximum(arr, 1000)
    assert result == list(range(1000))
    assert len(result) == 1000


def test_unsorted_duplicates_and_negatives():
    assert maximum([-7, 8, -7, 8, 0, -1, 5], 4) == [-1, 0, 5, 8]


def test_result_length_matches_k():
    arr = [4, 2, 9, -1, 7, 3]
    for k in range(len(arr) + 1):
        assert len(maximum(arr, k)) == k


def test_two_elements_k_one():
    assert maximum([-1, -2], 1) == [-1]


def test_two_elements_k_two():
    assert maximum([2, -3], 2) == [-3, 2]
