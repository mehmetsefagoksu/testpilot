from solution import *


def test_empty_list():
    assert intersperse([], 4) == []


def test_docstring_example():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_single_element():
    assert intersperse([1], 4) == [1]


def test_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_two_elements_zero_delimiter():
    assert intersperse([1, 2], 0) == [1, 0, 2]


def test_single_element_zero_delimiter():
    assert intersperse([7], 0) == [7]


def test_negative_numbers():
    assert intersperse([-1, -2, -3], -9) == [-1, -9, -2, -9, -3]


def test_zeros():
    assert intersperse([0, 0, 0], 0) == [0, 0, 0, 0, 0]


def test_duplicates():
    assert intersperse([5, 5, 5, 5], 5) == [5, 5, 5, 5, 5, 5, 5]


def test_longer_list():
    assert intersperse([1, 2, 3, 4, 5], 100) == [1, 100, 2, 100, 3, 100, 4, 100, 5]


def test_input_not_mutated():
    numbers = [1, 2, 3]
    result = intersperse(numbers, 9)
    assert numbers == [1, 2, 3]
    assert result == [1, 9, 2, 9, 3]


def test_returns_new_list_for_empty():
    numbers = []
    result = intersperse(numbers, 3)
    assert result == []
    assert result is not numbers


def test_delimiter_larger_than_elements():
    assert intersperse([1, 2], 1000) == [1, 1000, 2]
