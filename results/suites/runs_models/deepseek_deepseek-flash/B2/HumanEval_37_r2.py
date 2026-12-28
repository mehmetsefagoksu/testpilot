from solution import *


def test_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_empty():
    assert sort_even([]) == []


def test_single():
    assert sort_even([7]) == [7]


def test_two_elements_unchanged():
    assert sort_even([5, 6]) == [5, 6]


def test_odd_indices_untouched():
    src = [9, 1, 3, 2, 5, 8, 1]
    assert sort_even(src) == [1, 1, 3, 2, 5, 8, 9]


def test_odd_length_with_duplicates():
    assert sort_even([4, 1, 2, 3, 1]) == [1, 1, 2, 3, 4]


def test_all_evens_equal():
    assert sort_even([2, 9, 2, 8, 2]) == [2, 9, 2, 8, 2]


def test_already_sorted():
    assert sort_even([1, 10, 3, 20, 5, 30]) == [1, 10, 3, 20, 5, 30]


def test_reversed_evens_even_length():
    assert sort_even([5, 1, 3, 2]) == [3, 1, 5, 2]


def test_negatives():
    assert sort_even([-1, 0, -5, 4, 3]) == [-5, 0, -1, 4, 3]


def test_does_not_mutate_input():
    src = [5, 6, 3, 4]
    out = sort_even(src)
    assert src == [5, 6, 3, 4]
    assert out == [3, 6, 5, 4]
