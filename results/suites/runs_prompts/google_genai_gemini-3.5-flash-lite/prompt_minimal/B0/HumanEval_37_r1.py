import pytest
from solution import sort_even


def test_sort_even_basic():
    # Example from docstring
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_sort_even_odd_length():
    # Example from docstring with odd length
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_sort_even_longer_list():
    # Even indices: [9, 5, 1, 3] -> sorted: [1, 3, 5, 9]
    # Odd indices:  [2, 4, 6]
    # Merged: [1, 2, 3, 4, 5, 6, 9]
    assert sort_even([9, 2, 5, 4, 1, 6, 3]) == [1, 2, 3, 4, 5, 6, 9]


def test_sort_even_empty_list():
    assert sort_even([]) == []


def test_sort_even_single_element():
    assert sort_even([42]) == [42]


def test_sort_even_already_sorted():
    assert sort_even([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_sort_even_reverse_sorted():
    # Even indices: [4, 2] -> sorted: [2, 4]
    # Odd indices:  [3, 1]
    # Merged: [2, 3, 4, 1]
    assert sort_even([4, 3, 2, 1]) == [2, 3, 4, 1]
