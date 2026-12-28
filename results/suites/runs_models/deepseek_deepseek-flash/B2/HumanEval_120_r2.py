import pytest

from solution import *


def test_example1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_example2():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_example3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_zero_returns_empty_list():
    assert maximum([1, 2, 3], 0) == []
    assert maximum([-5], 0) == []


def test_single_element_k_one():
    assert maximum([7], 1) == [7]


def test_all_negative():
    assert maximum([-1, -2, -3], 2) == [-2, -1]


def test_k_equals_length():
    arr = [5, 1, 3]
    assert maximum(arr, 3) == [1, 3, 5]


def test_result_is_sorted_ascending():
    result = maximum([9, 2, 8, 5, 1], 3)
    assert result == [5, 8, 9]
    assert result == sorted(result)


def test_duplicates_included():
    assert maximum([1, 1, 1, 2, 2], 3) == [1, 2, 2]


def test_boundary_values():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_zero_included():
    assert maximum([0, -1, 0, 5], 3) == [0, 0, 5]


def test_large_input():
    arr = list(range(-500, 500))
    result = maximum(arr, 10)
    assert result == list(range(490, 500))


def test_no_largest_taken():
    assert maximum([3, 4, 5], 1) == [5]
    assert maximum([-10, -20, -30], 1) == [-10]
