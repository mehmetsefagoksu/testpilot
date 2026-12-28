from solution import *


def test_docstring_example_1():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_docstring_example_2():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_empty_list():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([7]) == [7]


def test_two_elements():
    assert sort_even([2, 1]) == [2, 1]


def test_even_length_unsorted():
    assert sort_even([10, 1, 5, 2, 8, 3]) == [5, 1, 8, 2, 10, 3]


def test_odd_length_unsorted():
    assert sort_even([9, 1, 3, 2, 5]) == [3, 1, 5, 2, 9]


def test_already_sorted():
    assert sort_even([1, 5, 2, 6, 3, 7]) == [1, 5, 2, 6, 3, 7]


def test_negatives():
    assert sort_even([0, 1, -5, 2, -3, 3]) == [-5, 1, -3, 2, 0, 3]


def test_duplicates():
    assert sort_even([4, 9, 4, 8, 4, 7]) == [4, 9, 4, 8, 4, 7]


def test_length_three_decreasing_evens():
    assert sort_even([10, 9, 5]) == [5, 9, 10]


def test_all_equal():
    assert sort_even([1, 1, 1, 1, 1]) == [1, 1, 1, 1, 1]


def test_input_not_mutated():
    data = [5, 6, 3, 4]
    assert sort_even(data) == [3, 6, 5, 4]
    assert data == [5, 6, 3, 4]
