from solution import *


def test_intersperse_empty_list():
    assert intersperse([], 4) == []


def test_intersperse_empty_list_zero_delimiter():
    assert intersperse([], 0) == []


def test_intersperse_single_element():
    assert intersperse([1], 4) == [1]


def test_intersperse_single_element_zero_delimiter():
    assert intersperse([5], 0) == [5]


def test_intersperse_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_intersperse_basic():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_intersperse_many_elements():
    assert intersperse([1, 2, 3, 4, 5], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5]


def test_intersperse_negatives():
    assert intersperse([-1, -2, -3], -4) == [-1, -4, -2, -4, -3]


def test_intersperse_zero_elements_and_delimiter():
    assert intersperse([0, 0, 0], 0) == [0, 0, 0, 0, 0]


def test_intersperse_zero_delimiter_between_numbers():
    assert intersperse([1, 2], 0) == [1, 0, 2]


def test_intersperse_does_not_mutate_input():
    numbers = [1, 2, 3]
    result = intersperse(numbers, 9)
    assert numbers == [1, 2, 3]
    assert result == [1, 9, 2, 9, 3]
    assert result is not numbers


def test_intersperse_single_element_returns_new_list():
    numbers = [7]
    result = intersperse(numbers, 1)
    assert result == [7]
    assert result is not numbers


def test_intersperse_length():
    assert len(intersperse([1, 2, 3, 4], 0)) == 7
