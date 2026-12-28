import pytest
from solution import *


def test_docstring_example_one():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_docstring_example_two():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_docstring_example_three():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_empty_array():
    assert smallest_change([]) == 0


def test_single_element():
    assert smallest_change([42]) == 0


def test_two_equal_elements():
    assert smallest_change([5, 5]) == 0


def test_two_different_elements():
    assert smallest_change([5, 6]) == 1


def test_three_elements_palindrome():
    assert smallest_change([1, 2, 1]) == 0


def test_three_elements_non_palindrome():
    assert smallest_change([1, 2, 3]) == 1


def test_even_length_all_different_pairs():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_even_length_mixed():
    assert smallest_change([1, 2, 2, 1]) == 0


def test_even_length_partial_mismatch():
    assert smallest_change([1, 2, 3, 1]) == 1


def test_all_zeros():
    assert smallest_change([0, 0, 0, 0]) == 0


def test_negative_numbers_palindrome():
    assert smallest_change([-1, -2, -1]) == 0


def test_negative_numbers_non_palindrome():
    assert smallest_change([-1, -2, -3]) == 1


def test_mixed_negatives_and_positives():
    assert smallest_change([-1, 0, 1, 0, -1]) == 0
    assert smallest_change([-1, 0, 1, 2, -1]) == 1


def test_odd_length_middle_ignored():
    # The middle element is irrelevant for odd lengths
    assert smallest_change([1, 1, 999, 1, 1]) == 0
    assert smallest_change([1, 2, 999, 2, 1]) == 0


def test_odd_length_mismatches():
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_large_values():
    big = 10**18
    assert smallest_change([big, big]) == 0
    assert smallest_change([big, -big]) == 1


def test_length_six():
    assert smallest_change([1, 2, 3, 3, 2, 1]) == 0
    assert smallest_change([1, 2, 3, 4, 2, 1]) == 1


def test_symmetric_pair_mismatch_only():
    assert smallest_change([1, 2, 3, 1]) == 1  # outer match, inner mismatch


def test_outer_mismatch_inner_match():
    assert smallest_change([1, 2, 2, 3]) == 1  # outer mismatch, inner match


def test_count_only_outer_half():
    # Each mismatched pair counted once, not per element
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3
