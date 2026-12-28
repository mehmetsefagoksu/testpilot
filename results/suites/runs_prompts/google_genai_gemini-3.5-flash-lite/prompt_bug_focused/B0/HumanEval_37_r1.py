from solution import *


def test_sort_even_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_sort_even_empty_and_single():
    assert sort_even([]) == []
    assert sort_even([42]) == [42]


def test_sort_even_even_length():
    # Even length: len(evens) == len(odds)
    # Evens at indices 0, 2: [9, 1] -> sorted [1, 9]
    # Odds at indices 1, 3: [2, 5]
    # Expected: [1, 2, 9, 5]
    assert sort_even([9, 2, 1, 5]) == [1, 2, 9, 5]


def test_sort_even_odd_length():
    # Odd length: len(evens) > len(odds)
    # Evens at indices 0, 2, 4: [7, 3, 5] -> sorted [3, 5, 7]
    # Odds at indices 1, 3: [8, 2]
    # Expected: [3, 8, 5, 2, 7]
    assert sort_even([7, 8, 3, 2, 5]) == [3, 8, 5, 2, 7]


def test_sort_even_negative_numbers_and_duplicates():
    # Test with negative numbers and duplicate values in even positions
    # Evens: [-1, -5, 3, -1] -> sorted [-5, -1, -1, 3]
    # Odds: [0, 4, 2]
    # zip will pair up 3 pairs, leaving one extra even element at the end (3)
    # Expected: [-5, 0, -1, 4, -1, 2, 3]
    input_list = [-1, 0, -5, 4, 3, 2, -1]
    assert sort_even(input_list) == [-5, 0, -1, 4, -1, 2, 3]
