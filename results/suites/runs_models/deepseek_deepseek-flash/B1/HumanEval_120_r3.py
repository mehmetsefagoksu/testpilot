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


def test_k_equals_len():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_single_element():
    assert maximum([7], 1) == [7]
    assert maximum([-7], 1) == [-7]


def test_duplicates():
    assert maximum([5, 5, 5, 5], 3) == [5, 5, 5]


def test_all_negative():
    assert maximum([-1, -2, -3, -4], 2) == [-2, -1]


def test_all_zeros():
    assert maximum([0, 0, 0], 2) == [0, 0]


def test_zero_and_negative():
    assert maximum([-1, 0, 1], 2) == [0, 1]


def test_mixed():
    assert maximum([10, -10, 5, 0, 3], 3) == [3, 5, 10]


def test_descending_input():
    assert maximum([5, 4, 3, 2, 1], 2) == [4, 5]


def test_boundaries():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]
    assert maximum([-1000, 1000, 0], 3) == [-1000, 0, 1000]


def test_returns_list():
    res = maximum([1, 2, 3], 2)
    assert isinstance(res, list)


def test_repeated_calls():
    assert maximum([1, 2, 3, 4], 2) == [3, 4]
    arr = [4, 3, 2, 1]
    assert maximum(arr, 2) == [3, 4]
