from solution import *


def test_empty_list():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([5]) == [5]


def test_two_elements():
    assert sort_even([5, 2]) == [5, 2]


def test_docstring_example_1():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_docstring_example_2():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_already_sorted_even_indices():
    assert sort_even([1, 2, 3, 4, 5, 6]) == [1, 2, 3, 4, 5, 6]


def test_unsorted_even_indices_odd_length():
    assert sort_even([9, 1, 3, 2, 5]) == [3, 1, 5, 2, 9]


def test_unsorted_even_indices_even_length():
    assert sort_even([8, 1, 6, 2, 4, 3]) == [4, 1, 6, 2, 8, 3]


def test_odds_are_untouched():
    original = [10, 99, 2, 77, 5, 55]
    result = sort_even(original)
    assert result[1::2] == [99, 77, 55]


def test_even_positions_are_sorted():
    original = [10, 0, 2, 0, 5, 0, 1]
    result = sort_even(original)
    assert result[0::2] == [1, 2, 5, 10]


def test_negative_values():
    assert sort_even([3, -1, -2, 4, 0]) == [-2, -1, 0, 4, 3]


def test_duplicates():
    assert sort_even([2, 1, 2, 3, 1]) == [1, 1, 2, 3, 2]


def test_does_not_mutate_input():
    original = [5, 6, 3, 4, 1]
    copy = original[:]
    sort_even(original)
    assert original == copy


def test_returns_new_list():
    original = [5, 6, 3, 4]
    result = sort_even(original)
    assert result is not original


def test_empty_input_returns_new_list():
    original = []
    result = sort_even(original)
    assert result == []
    assert result is not original


def test_large_reversed_even_positions():
    original = [9, 1, 7, 2, 5, 3, 3, 4, 1]
    result = sort_even(original)
    assert result == [1, 1, 3, 2, 5, 3, 7, 4, 9]
