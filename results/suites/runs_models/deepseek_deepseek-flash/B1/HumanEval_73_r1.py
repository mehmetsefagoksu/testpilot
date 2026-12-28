from solution import *


def test_docstring_example_one():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_docstring_example_two():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_docstring_example_three():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_single_element():
    assert smallest_change([1]) == 0


def test_two_equal_elements():
    assert smallest_change([1, 1]) == 0


def test_two_different_elements():
    assert smallest_change([1, 2]) == 1


def test_all_same_long_array():
    assert smallest_change([7, 7, 7, 7, 7, 7]) == 0


def test_all_different():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_all_different_even_length():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_odd_length_with_different_pairs():
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_even_length_one_mismatch_inner():
    # pairs (1,2) and (2,3) both differ -> 2 changes
    assert smallest_change([1, 2, 3, 2]) == 2


def test_negative_numbers_palindrome():
    assert smallest_change([-1, -2, -3, -2, -1]) == 0


def test_negative_numbers_non_palindrome():
    # pairs (-1,-1) equal, (-2,3) differ -> 1 change
    assert smallest_change([-1, -2, 3, -1]) == 1


def test_zeros():
    assert smallest_change([0, 0, 0]) == 0


def test_zero_and_nonzero():
    assert smallest_change([0, 5]) == 1


def test_large_values():
    assert smallest_change([10**9, -10**9]) == 1


def test_long_palindrome():
    arr = [1, 2, 3, 4, 5, 5, 4, 3, 2, 1]
    assert smallest_change(arr) == 0


def test_long_palindrome_with_mismatches():
    # pairs: (1,1) ok, (9,8) diff, (3,3) ok, (4,4) ok, (5,5) ok -> 1
    arr = [1, 9, 3, 4, 5, 5, 4, 3, 8, 1]
    assert smallest_change(arr) == 1
