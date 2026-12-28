from solution import *


def test_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_empty_list():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([7]) == [7]


def test_single_negative_element():
    assert sort_even([-3]) == [-3]


def test_two_elements():
    assert sort_even([4, 1]) == [4, 1]
    assert sort_even([1, 4]) == [1, 4]


def test_odd_length_sorted_evens():
    assert sort_even([9, 1, 5]) == [5, 1, 9]


def test_even_length_sorted_evens():
    assert sort_even([9, 1, 5, 2]) == [5, 1, 9, 2]


def test_negatives():
    assert sort_even([-1, 5, -9, 3, 0]) == [-9, 5, -1, 3, 0]


def test_with_duplicates():
    assert sort_even([3, 1, 3, 1, 2]) == [2, 1, 3, 1, 3]


def test_all_equal():
    assert sort_even([2, 2, 2, 2]) == [2, 2, 2, 2]


def test_already_sorted_evens():
    assert sort_even([1, 10, 2, 20, 3]) == [1, 10, 2, 20, 3]


def test_reversed_evens():
    assert sort_even([9, 4, 7, 4, 5]) == [5, 4, 7, 4, 9]


def test_input_not_mutated():
    data = [5, 6, 3, 4]
    original = data[:]
    result = sort_even(data)
    assert result == [3, 6, 5, 4]
    assert data == original


def test_input_not_mutated_odd_length():
    data = [9, 1, 5, 2, 0]
    original = data[:]
    result = sort_even(data)
    assert result == [0, 1, 5, 2, 9]
    assert data == original


def test_large_values():
    assert sort_even([10**18, 0, -10**18]) == [-10**18, 0, 10**18]


def test_mixed_types_str():
    assert sort_even(["c", 1, "a", 2, "b"]) == ["a", 1, "b", 2, "c"]


def test_length_preserved():
    for n in range(0, 8):
        data = list(range(n, 0, -1))
        assert len(sort_even(data)) == n


def test_odd_indices_unchanged():
    data = [8, 100, 2, 200, 6, 300, 4]
    result = sort_even(data)
    assert result[1::2] == [100, 200, 300]
    assert result[0::2] == [2, 4, 6, 8]
