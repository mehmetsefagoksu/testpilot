import pytest
from solution import *


def test_empty_list():
    assert intersperse([], 4) == []


def test_empty_list_negative_delimiter():
    assert intersperse([], -10) == []


def test_single_element():
    assert intersperse([1], 4) == [1]


def test_single_element_returns_new_list():
    numbers = [7]
    result = intersperse(numbers, 0)
    assert result == [7]
    assert result is not numbers


def test_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_docstring_example():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_many_elements():
    assert intersperse([1, 2, 3, 4, 5], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5]


def test_delimiter_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_negative_numbers():
    assert intersperse([-1, -2, -3], -9) == [-1, -9, -2, -9, -3]


def test_negative_delimiter():
    assert intersperse([1, 2], -1) == [1, -1, 2]


def test_duplicate_elements():
    assert intersperse([5, 5, 5], 5) == [5, 5, 5, 5, 5]


def test_duplicate_delimiter_matches_elements():
    assert intersperse([2, 2], 2) == [2, 2, 2]


def test_large_delimiter():
    assert intersperse([1, 2, 3], 10**9) == [1, 10**9, 2, 10**9, 3]


def test_input_not_mutated():
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]


def test_output_length():
    numbers = [1, 2, 3, 4]
    result = intersperse(numbers, 9)
    assert len(result) == 2 * len(numbers) - 1


def test_empty_output_length():
    assert len(intersperse([], 9)) == 0


def test_single_element_output_length():
    assert len(intersperse([1], 9)) == 1
