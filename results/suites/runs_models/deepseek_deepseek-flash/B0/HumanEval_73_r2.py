from solution import *


def test_docstring_example_1():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_docstring_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_docstring_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_empty_array():
    assert smallest_change([]) == 0


def test_single_element():
    assert smallest_change([7]) == 0


def test_two_equal_elements():
    assert smallest_change([5, 5]) == 0


def test_two_different_elements():
    assert smallest_change([5, 6]) == 1


def test_even_length_already_palindrome():
    assert smallest_change([1, 2, 2, 1]) == 0


def test_even_length_all_pairs_differ():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_even_length_only_inner_pair_differs():
    assert smallest_change([1, 2, 3, 1]) == 1


def test_even_length_only_outer_pair_differs():
    assert smallest_change([9, 2, 2, 1]) == 1


def test_odd_length_all_pairs_differ():
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_odd_length_single_mismatch():
    assert smallest_change([1, 2, 3, 2, 2]) == 1


def test_middle_element_ignored():
    # Middle element is never compared against anything
    assert smallest_change([1, 99, 1]) == 0


def test_negatives_and_zero():
    assert smallest_change([-1, 0, -1]) == 0
    assert smallest_change([-1, 0, 1]) == 1


def test_large_values():
    big = 10**18
    assert smallest_change([big, -big]) == 1
    assert smallest_change([big, 0, big]) == 0


def test_alternating_array():
    assert smallest_change([1, 2, 1, 2]) == 2


def test_all_same_large_array():
    assert smallest_change([3] * 101) == 0


def test_return_type_is_int():
    result = smallest_change([1, 2, 3, 5, 4, 7, 9, 6])
    assert isinstance(result, int)
