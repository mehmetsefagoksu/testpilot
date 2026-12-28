from solution import maximum
import pytest


def test_example_1():
    arr = [-3, -4, 5]
    k = 3
    assert maximum(arr, k) == [-4, -3, 5]


def test_example_2():
    arr = [4, -4, 4]
    k = 2
    assert maximum(arr, k) == [4, 4]


def test_example_3():
    arr = [-3, 2, 1, 2, -1, -2, 1]
    k = 1
    assert maximum(arr, k) == [2]


def test_k_is_zero():
    arr = [1, 2, 3, 4, 5]
    k = 0
    assert maximum(arr, k) == []


def test_k_equals_length():
    arr = [3, 1, 4, 2]
    k = 4
    assert maximum(arr, k) == [1, 2, 3, 4]


def test_array_with_duplicates():
    arr = [5, 5, 5, 5]
    k = 2
    assert maximum(arr, k) == [5, 5]


def test_negative_numbers():
    arr = [-10, -5, -20, -1]
    k = 2
    assert maximum(arr, k) == [-5, -1]


def test_mixed_numbers():
    arr = [-1000, 0, 1000, 500, -500]
    k = 3
    assert maximum(arr, k) == [0, 500, 1000]


def test_single_element_array():
    arr = [42]
    k = 1
    assert maximum(arr, k) == [42]
