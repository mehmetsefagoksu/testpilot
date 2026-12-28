from solution import *


def test_example1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_example2():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_example3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_zero():
    assert maximum([1, 2, 3], 0) == []


def test_k_zero_single_element():
    assert maximum([5], 0) == []


def test_single_element_full():
    assert maximum([5], 1) == [5]


def test_k_equals_length():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_k_equals_length_negatives():
    assert maximum([-1, -5, -3], 3) == [-5, -3, -1]


def test_already_sorted():
    assert maximum([1, 2, 3, 4, 5], 3) == [3, 4, 5]


def test_reverse_sorted():
    assert maximum([5, 4, 3, 2, 1], 3) == [3, 4, 5]


def test_duplicates_kept():
    assert maximum([1, 1, 1, 1], 2) == [1, 1]


def test_all_zeros():
    assert maximum([0, 0, 0], 2) == [0, 0]


def test_mixed_zeros_and_negatives():
    assert maximum([0, -1, -2], 2) == [-1, 0]


def test_boundary_values():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_large_k_edge():
    assert maximum([-1000, 1000], 1) == [1000]


def test_result_sorted_ascending():
    res = maximum([9, 1, 8, 2, 7], 3)
    assert res == [7, 8, 9]
    assert res == sorted(res)


def test_length_of_result():
    arr = list(range(100))
    assert len(maximum(arr, 10)) == 10
    assert maximum(arr, 10) == list(range(90, 100))


def test_mutates_but_returns_correct_slice():
    arr = [3, 1, 2]
    assert maximum(arr, 2) == [2, 3]


def test_negative_only():
    assert maximum([-5, -1, -3, -2], 2) == [-2, -1]
