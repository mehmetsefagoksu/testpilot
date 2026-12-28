from solution import maximum
import pytest


def test_basic_examples():
    # Example 1
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]
    # Example 2
    assert maximum([4, -4, 4], 2) == [4, 4]
    # Example 3
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_zero():
    # Boundary: k == 0 should return an empty list immediately
    assert maximum([1, 2, 3], 0) == []
    assert maximum([-5, 0, 5], 0) == []


def test_k_equals_length():
    # Boundary: k == len(arr) should return the sorted entire array
    arr = [3, 1, 2]
    assert maximum(arr, 3) == [1, 2, 3]


def test_single_element_array():
    # Edge case: len(arr) == 1
    assert maximum([42], 1) == [42]


def test_duplicates_handling():
    # Ensure duplicates are correctly sliced and sorted
    assert maximum([5, 5, 5, 5], 2) == [5, 5]
    assert maximum([1, 3, 2, 3, 3], 3) == [3, 3, 3]


def test_negative_numbers_and_zeros():
    # Array with negative numbers, zeros, and mixed signs
    assert maximum([-10, -20, -5, 0], 2) == [-5, 0]
    assert maximum([-100, 0, 100], 2) == [0, 100]
