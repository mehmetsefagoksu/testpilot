import pytest
from solution import sort_even


def test_docstring_first_example():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_docstring_second_example():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_empty_list():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([42]) == [42]


def test_two_elements_sorted_by_even():
    assert sort_even([4, 2]) == [4, 2]


def test_two_elements_reversed_even_position_kept():
    # only one even index (0), so nothing changes
    assert sort_even([9, 1]) == [9, 1]


def test_three_elements_evens_reversed():
    assert sort_even([3, 1, 2]) == [2, 1, 3]


def test_four_elements_odds_untouched():
    assert sort_even([10, 99, 30, 88]) == [10, 99, 30, 88]


def test_four_elements_mixed():
    assert sort_even([10, 1, 2, 3]) == [2, 1, 10, 3]


def test_five_elements_evens_sorted_odd_len():
    assert sort_even([5, 1, 3, 2, 4]) == [3, 1, 4, 2, 5]


def test_negatives():
    assert sort_even([-1, 0, -5, 3, 2]) == [-5, 0, -1, 3, 2]


def test_duplicates_evens():
    assert sort_even([2, 9, 2, 8, 1]) == [1, 9, 2, 8, 2]


def test_all_same():
    assert sort_even([7, 7, 7, 7, 7]) == [7, 7, 7, 7, 7]


def test_even_length_with_large_ints():
    assert sort_even([100, -5, -100, 5]) == [-100, -5, 100, 5]


def test_odd_length_zeros_and_values():
    assert sort_even([0, 5, -3, 1, 0]) == [-3, 5, 0, 1, 0]


def test_six_elements():
    assert sort_even([7, 2, 1, 3, 5, 6]) == [1, 2, 5, 3, 7, 6]


def test_seven_elements():
    assert sort_even([7, 2, 1, 3, 5, 6, 0]) == [0, 2, 1, 3, 5, 6, 7]


def test_does_not_mutate_input():
    original = [5, 6, 3, 4]
    copy = original[:]
    result = sort_even(original)
    assert original == copy
    assert result == [3, 6, 5, 4]
    assert result is not original


def test_does_not_mutate_input_odd_length():
    original = [3, 1, 2]
    copy = original[:]
    result = sort_even(original)
    assert original == copy
    assert result == [2, 1, 3]

    # Additional direct docstring checks
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]
