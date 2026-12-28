from solution import *


def test_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_empty():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([7]) == [7]
    assert sort_even([0]) == [0]
    assert sort_even([-3]) == [-3]


def test_two_elements_no_change():
    assert sort_even([2, 1]) == [2, 1]
    assert sort_even([5, 9]) == [5, 9]


def test_even_length_sorted_evens():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]
    assert sort_even([9, 1, 4, 2, 0, 8]) == [0, 1, 4, 2, 9, 8]


def test_odd_length_sorted_evens():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([9, 4, 7, 2, 1]) == [1, 4, 7, 2, 9]


def test_odd_positions_untouched():
    assert sort_even([4, 100, 2, 200, 6, 300]) == [2, 100, 4, 200, 6, 300]


def test_negatives_and_zero():
    assert sort_even([-5, 0, -1, 3, 2]) == [-5, 0, -1, 3, 2]
    assert sort_even([5, 0, -1, 3, -10]) == [-10, 0, -1, 3, 5]


def test_duplicates():
    assert sort_even([2, 1, 2, 4, 2]) == [2, 1, 2, 4, 2]
    assert sort_even([3, 1, 3, 2, 3, 5, 3]) == [3, 1, 3, 2, 3, 5, 3]


def test_reversed_even_indices():
    assert sort_even([8, 1, 6, 2, 4]) == [4, 1, 6, 2, 8]
    assert sort_even([8, 1, 6, 2, 4, 3]) == [4, 1, 6, 2, 8, 3]


def test_all_equal():
    assert sort_even([5, 5, 5, 5, 5]) == [5, 5, 5, 5, 5]


def test_does_not_mutate_input():
    lst = [5, 6, 3, 4]
    sort_even(lst)
    assert lst == [5, 6, 3, 4]


def test_returns_new_list():
    lst = [1, 2, 3]
    result = sort_even(lst)
    assert result is not lst


def test_large_numbers_and_long_list():
    lst = [1000000, -1, 1, 0, 500, 7, -500, 8, 0, 9]
    assert sort_even(lst) == [-500, -1, 0, 0, 1, 7, 500, 8, 1000000, 9]
