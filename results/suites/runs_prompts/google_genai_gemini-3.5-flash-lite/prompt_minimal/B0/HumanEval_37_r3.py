import pytest
from solution import sort_even


def test_sort_even_basic():
    # Example from docstring
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_sort_even_example():
    # Example from docstring
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_sort_even_even_length():
    # Even elements: [4, 1, 2] -> sorted: [1, 2, 4]
    # Odd elements:  [3, 5]
    # Result should alternate: [1, 3, 2, 5, 4]
    assert sort_even([4, 3, 1, 5, 2]) == [1, 3, 2, 5, 4]


def test_sort_even_empty_list():
    assert sort_even([]) == []


def test_sort_even_single_element():
    assert sort_even([42]) == [42]


def test_sort_even_two_elements():
    assert sort_even([10, 5]) == [10, 5]
    assert sort_even([20, 5, 10]) == [10, 5, 20]


def test_sort_even_already_sorted():
    assert sort_even([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_sort_even_reverse_sorted():
    # Even elements: [5, 3, 1] -> sorted: [1, 3, 5]
    # Odd elements:  [4, 2]
    # Result: [1, 4, 3, 2, 5]
    assert sort_even([5, 4, 3, 2, 1]) == [1, 4, 3, 2, 5]
