from solution import *


def test_example_1():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_empty():
    assert smallest_change([]) == 0


def test_single_element():
    assert smallest_change([7]) == 0


def test_two_equal():
    assert smallest_change([1, 1]) == 0


def test_two_different():
    assert smallest_change([1, 2]) == 1


def test_three_elements_mismatch():
    assert smallest_change([1, 2, 3]) == 1


def test_three_elements_palindrome():
    assert smallest_change([4, 9, 4]) == 0


def test_all_pairs_differ():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_negatives_and_zero():
    assert smallest_change([-1, 0, 1]) == 1
    assert smallest_change([-5, 2, -5]) == 0
    assert smallest_change([0, 0, 0, 0]) == 0


def test_long_even_array():
    arr = [1, 2, 3, 4, 5, 6]
    assert smallest_change(arr) == 3


def test_long_odd_array():
    arr = [1, 2, 3, 4, 3, 2, 9]
    assert smallest_change(arr) == 1


def test_large_values():
    assert smallest_change([10**9, -(10**9), 10**9]) == 0
    assert smallest_change([10**9, -(10**9)]) == 1
