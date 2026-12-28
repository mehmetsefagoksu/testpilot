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
    assert maximum([], 0) == []


def test_k_equals_length_returns_whole_sorted_array():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]
    assert maximum([-1, -5, -3], 3) == [-5, -3, -1]


def test_single_element():
    assert maximum([7], 1) == [7]
    assert maximum([-7], 1) == [-7]


def test_returns_k_largest_sorted():
    arr = [5, 1, 9, 3, 7, 2, 8]
    assert maximum(arr, 3) == [7, 8, 9]
    assert maximum(arr, 4) == [5, 7, 8, 9]


def test_duplicates_kept():
    assert maximum([1, 1, 1, 2, 2], 4) == [1, 1, 2, 2]


def test_all_negative():
    arr = [-1, -2, -3, -4, -5]
    assert maximum(arr, 2) == [-2, -1]
    assert maximum(arr, 4) == [-4, -3, -2, -1]


def test_all_zeros():
    assert maximum([0, 0, 0], 2) == [0, 0]


def test_boundary_values():
    arr = [-1000, 1000, 0, -1, 1]
    assert maximum(arr, 1) == [1000]
    assert maximum(arr, 5) == [-1000, -1, 0, 1, 1000]


def test_length_of_result_is_k():
    arr = list(range(10))
    for k in range(len(arr) + 1):
        res = maximum(arr, k)
        assert len(res) == k
        assert res == sorted(arr)[len(arr) - k:]


def test_input_list_is_mutated_to_sorted():
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]


def test_unsorted_input_returned_sorted():
    assert maximum([10, -10, 5, 0, 5], 3) == [5, 5, 10]
