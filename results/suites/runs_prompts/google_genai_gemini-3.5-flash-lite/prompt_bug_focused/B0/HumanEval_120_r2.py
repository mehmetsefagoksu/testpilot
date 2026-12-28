from solution import maximum
import pytest


def test_basic_examples():
    # Example 1
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]
    # Example 2
    assert maximum([4, -4, 4], 2) == [4, 4]
    # Example 3
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_equals_zero():
    # Boundary condition: k == 0 should return an empty list immediately
    assert maximum([1, 2, 3], 0) == []
    assert maximum([-1000, 0, 1000], 0) == []
    assert maximum([5], 0) == []


def test_k_equals_len_arr():
    # Boundary condition: k equals the length of the array
    arr = [3, 1, 2]
    assert maximum(arr, 3) == [1, 2, 3]


def test_single_element_array():
    assert maximum([42], 1) == [42]


def test_negative_numbers_and_zeros():
    arr = [-5, -1, -3, 0, -2]
    # Taking top 2 largest
    assert maximum(arr, 2) == [-1, 0]


def test_duplicate_values():
    arr = [5, 5, 5, 1, 2]
    assert maximum(arr, 3) == [5, 5, 5]


def test_full_range_limits():
    # Testing with extreme boundaries mentioned in the docstring
    arr = [-1000, 1000, 0]
    assert maximum(arr, 2) == [0, 1000]
