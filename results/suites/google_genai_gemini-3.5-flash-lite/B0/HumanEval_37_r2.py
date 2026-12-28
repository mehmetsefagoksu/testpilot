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


def test_sort_even_odd_length_list():
    # evens: [5, 3, 1] -> sorted: [1, 3, 5]
    # odds: [2, 4]
    # result should interleave [1, 2, 3, 4, 5]
    assert sort_even([5, 2, 3, 4, 1]) == [1, 2, 3, 4, 5]


def test_sort_even_even_length_list():
    # evens: [9, 1, 5] -> sorted: [1, 5, 9]
    # odds: [2, 4, 6]
    # result: [1, 2, 5, 4, 9, 6]
    assert sort_even([9, 2, 1, 4, 5, 6]) == [1, 2, 5, 4, 9, 6]


def test_sort_even_with_negatives_and_duplicates():
    # evens: [-2, 5, 0, 5] -> sorted: [-2, 0, 5, 5]
    # odds: [3, 1, -1]
    assert sort_even([-2, 3, 5, 1, 0, -1, 5]) == [-2, 3, 0, 1, 5, -1, 5]
