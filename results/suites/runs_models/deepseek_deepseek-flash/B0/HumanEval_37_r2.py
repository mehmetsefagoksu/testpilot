from solution import *


def test_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_empty_list():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([42]) == [42]
    assert sort_even([-7]) == [-7]
    assert sort_even([0]) == [0]


def test_two_elements():
    assert sort_even([1, 2]) == [1, 2]
    assert sort_even([5, 2]) == [5, 2]
    assert sort_even([2, 5]) == [2, 5]


def test_odd_length_unsorted():
    assert sort_even([3, 10, 1]) == [1, 10, 3]
    assert sort_even([9, 8, 7, 6, 5]) == [5, 8, 7, 6, 9]


def test_even_length_unsorted():
    assert sort_even([4, 1, 2, 3]) == [2, 1, 4, 3]
    assert sort_even([10, 20, 30, 40, 50, 60]) == [10, 20, 30, 40, 50, 60]
    assert sort_even([6, 2, 4, 8, 2, 0]) == [2, 2, 4, 8, 6, 0]


def test_negatives_and_zero():
    assert sort_even([0, -1, -5, 3, 2]) == [-5, -1, 0, 3, 2]
    assert sort_even([-3, 5, -1, 7]) == [-3, 5, -1, 7]
    assert sort_even([-2, 1, 0, 2]) == [-2, 1, 0, 2]


def test_duplicates():
    assert sort_even([2, 1, 2, 3, 1]) == [1, 1, 2, 3, 2]
    assert sort_even([1, 5, 1, 5]) == [1, 5, 1, 5]


def test_all_equal():
    assert sort_even([7, 7, 7, 7, 7]) == [7, 7, 7, 7, 7]


def test_descending_evens():
    assert sort_even([5, 0, 3, 0, 1]) == [1, 0, 3, 0, 5]
    assert sort_even([4, 0, 2, 0, 0, 0, 8]) == [0, 0, 2, 0, 4, 0, 8]


def test_odd_positions_unchanged():
    # Verify odd-indexed values keep their exact positions
    data = [9, 'a', 1, 'b', 5, 'c', 3]
    result = sort_even(data)
    assert result[1::2] == ['a', 'b', 'c']
    assert result[0::2] == [1, 3, 5, 9]


def test_input_not_mutated():
    data = [5, 6, 3, 4]
    original = list(data)
    result = sort_even(data)
    assert data == original
    assert result == [3, 6, 5, 4]


def test_returns_new_list():
    data = [2, 1, 4, 3]
    result = sort_even(data)
    assert result is not data


def test_larger_odd_length():
    assert sort_even([100, 1, 2, 3, 50, 4, 7, 8, 0]) == [0, 1, 2, 3, 7, 4, 50, 8, 100]
