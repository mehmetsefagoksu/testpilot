import pytest
from solution import *


def test_example1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_example2():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_example3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_zero():
    assert maximum([1, 2, 3], 0) == []
    assert maximum([-5], 0) == []


def test_k_equals_length():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]
    assert maximum([-1, -2, -3], 3) == [-3, -2, -1]
    assert maximum([5], 1) == [5]


def test_single_element():
    assert maximum([0], 1) == [0]
    assert maximum([-7], 1) == [-7]


def test_k_one():
    assert maximum([1, 5, 3, 9, 2], 1) == [9]
    assert maximum([-1, -5, -3], 1) == [-1]


def test_sorted_output_with_duplicates():
    assert maximum([1, 1, 1, 1], 3) == [1, 1, 1]
    assert maximum([2, 2, 1, 3, 3], 4) == [2, 2, 3, 3]


def test_negative_numbers():
    assert maximum([-10, -20, -30, -40], 2) == [-20, -10]


def test_mixed_positives_and_negatives():
    assert maximum([-1, 0, 1, -2, 2, -3, 3], 3) == [1, 2, 3]


def test_boundary_values():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]
    assert maximum([-1000, -999, 1000], 1) == [1000]


def test_input_not_mutated_expectation_of_result_only():
    # The function sorts in place, but the returned value must be correct.
    arr = [3, 1, 2]
    result = maximum(arr, 2)
    assert result == [2, 3]


def test_result_length():
    arr = list(range(10))
    for k in range(0, 11):
        assert len(maximum(arr[:], k)) == k


def test_large_case():
    arr = list(range(-500, 500))
    assert maximum(arr[:], 3) == [497, 498, 499]
