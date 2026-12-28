import pytest
from solution import sort_even


def test_sort_even_basic():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_sort_even_mixed():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_sort_even_empty_list():
    assert sort_even([]) == []


def test_sort_even_single_element():
    assert sort_even([42]) == [42]


def test_sort_even_two_elements():
    assert sort_even([10, 5]) == [5, 10]


def test_sort_even_unsorted_evens():
    # Evens are at indices 0, 2, 4: [9, 1, 5] -> sorted: [1, 5, 9]
    # Odds are at indices 1, 3: [4, 2]
    # Result should alternate: 1, 4, 5, 2, 9
    assert sort_even([9, 4, 1, 2, 5]) == [1, 4, 5, 2, 9]


def test_sort_even_with_duplicates():
    assert sort_even([4, 1, 2, 3, 4, 2]) == [2, 1, 4, 3, 4, 2]


def test_sort_even_negative_numbers():
    assert sort_even([-1, 5, -3, 2, 0]) == [-3, 5, -1, 2, 0]
