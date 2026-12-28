from solution import *


def test_sort_even_docstring_example_1():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_sort_even_docstring_example_2():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_sort_even_empty_list():
    assert sort_even([]) == []


def test_sort_even_single_element():
    assert sort_even([42]) == [42]


def test_sort_even_two_elements():
    assert sort_even([10, 5]) == [5, 10]


def test_sort_even_already_sorted():
    assert sort_even([1, 9, 3, 8, 5]) == [1, 9, 3, 8, 5]


def test_sort_even_reverse_sorted():
    assert sort_even([5, 2, 3, 4, 1]) == [1, 2, 3, 4, 5]


def test_sort_even_with_negatives_and_duplicates():
    assert sort_even([-1, 10, -5, 2, 0, 8]) == [-5, 10, -1, 2, 0, 8]
