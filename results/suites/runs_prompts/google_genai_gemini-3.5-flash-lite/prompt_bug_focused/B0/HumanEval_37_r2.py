from solution import *


def test_sort_even_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_sort_even_empty_and_single():
    assert sort_even([]) == []
    assert sort_even([42]) == [42]


def test_sort_even_even_length():
    # Even length list: number of even indices equals number of odd indices
    assert sort_even([4, 1, 3, 2]) == [3, 1, 4, 2]
    assert sort_even([10, 20, 5, 40, 30, 60]) == [5, 20, 10, 40, 30, 60]


def test_sort_even_odd_length():
    # Odd length list: number of even indices is greater than number of odd indices by 1
    assert sort_even([7, 2, 1, 4, 5]) == [1, 2, 5, 4, 7]
    assert sort_even([9, 0, 8, 1, 7, 2, 6]) == [6, 0, 7, 1, 8, 2, 9]


def test_sort_even_negative_numbers_and_duplicates():
    assert sort_even([-1, 5, -3, 2, 0]) == [-3, 5, -1, 2, 0]
    assert sort_even([2, 1, 2, 3, 1]) == [1, 1, 2, 3, 2]


def test_sort_even_already_sorted():
    assert sort_even([1, 5, 2, 6, 3]) == [1, 5, 2, 6, 3]


def test_sort_even_reverse_sorted():
    assert sort_even([3, 2, 2, 1, 1]) == [1, 2, 1, 1, 3]
