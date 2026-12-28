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


def test_three_elements_first_last_differ():
    assert smallest_change([1, 2, 3]) == 1


def test_three_elements_palindrome():
    assert smallest_change([1, 2, 1]) == 0


def test_all_elements_distinct_even_length():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_all_elements_distinct_odd_length():
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_all_same_elements():
    assert smallest_change([9, 9, 9, 9, 9, 9]) == 0


def test_all_same_zeros():
    assert smallest_change([0, 0, 0, 0]) == 0


def test_negatives_palindrome():
    assert smallest_change([-1, -2, -3, -2, -1]) == 0


def test_negatives_not_palindrome():
    # pairs: (-1, -1) match, (-2, -3) mismatch -> 1
    assert smallest_change([-1, -2, -3, -1]) == 1


def test_negatives_all_pairs_mismatch():
    assert smallest_change([-1, -2, -3, -4]) == 2


def test_mixed_signs():
    assert smallest_change([-1, 0, 1, 0, -1]) == 0
    assert smallest_change([-1, 0, 1, 0, 2]) == 1


def test_only_first_pair_off_behind():
    assert smallest_change([1, 2, 3, 3, 2, 0]) == 1


def test_all_pairs_off():
    assert smallest_change([1, 2, 3, 4, 5, 6, 7, 8]) == 4


def test_six_elements_one_mismatch_in_middle():
    assert smallest_change([1, 2, 3, 4, 2, 1]) == 1


def test_large_values():
    # pairs: (1e9, 1e9) match, (1e9, -1e9) mismatch -> 1
    assert smallest_change([10 ** 9, 10 ** 9, -10 ** 9, 10 ** 9]) == 1


def test_length_four_palindrome():
    assert smallest_change([4, 5, 5, 4]) == 0


def test_length_four_single_mismatch():
    assert smallest_change([4, 5, 6, 4]) == 1


def test_input_not_mutated():
    arr = [1, 2, 3, 4, 3, 2, 2]
    original = list(arr)
    smallest_change(arr)
    assert arr == original


def test_returns_int():
    result = smallest_change([1, 2, 3, 2, 1])
    assert isinstance(result, int)
