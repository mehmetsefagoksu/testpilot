from solution import *


def test_example1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_example2():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_example3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_equals_zero():
    assert maximum([1, 2, 3], 0) == []


def test_k_equals_zero_single_element():
    assert maximum([5], 0) == []


def test_k_zero_all_negative():
    assert maximum([-3, -4, 5], 0) == []


def test_single_element_k_one():
    assert maximum([7], 1) == [7]


def test_single_element_negative():
    assert maximum([-7], 1) == [-7]


def test_k_equals_len_sorted_ascending():
    assert maximum([1, 2, 3], 3) == [1, 2, 3]


def test_k_equals_len_unsorted():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_k_equals_len_all_negative():
    assert maximum([-1, -5, -3], 3) == [-5, -3, -1]


def test_duplicates_picked():
    assert maximum([1, 5, 5, 5, 2], 3) == [5, 5, 5]


def test_duplicates_partially_picked():
    assert maximum([5, 5, 5, 1], 2) == [5, 5]


def test_negative_and_zero():
    assert maximum([-1, 0, 1], 2) == [0, 1]


def test_zero_is_maximum():
    assert maximum([0, -1, -2], 1) == [0]


def test_all_negatives_k_two():
    assert maximum([-10, -2, -8, -4], 2) == [-4, -2]


def test_boundary_values():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_boundary_values_all():
    assert maximum([1000, -1000, 500, -500], 4) == [-1000, -500, 500, 1000]


def test_already_sorted_input():
    assert maximum([1, 2, 3, 4, 5], 2) == [4, 5]


def test_reverse_sorted_input():
    assert maximum([5, 4, 3, 2, 1], 3) == [3, 4, 5]


def test_large_input():
    arr = list(range(1000))
    assert maximum(arr, 5) == [995, 996, 997, 998, 999]
    assert maximum(arr, 0) == []
    assert maximum(arr, 1000) == list(range(1000))


def test_large_input_negative():
    arr = list(range(-1000, 0))
    assert maximum(arr, 3) == [-3, -2, -1]
