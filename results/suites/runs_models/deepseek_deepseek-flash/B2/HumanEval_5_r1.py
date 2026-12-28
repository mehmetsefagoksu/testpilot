from solution import *


def test_intersperse_empty_list():
    assert intersperse([], 4) == []


def test_intersperse_docstring_example():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_intersperse_single_element():
    assert intersperse([5], 0) == [5]


def test_intersperse_single_element_negative():
    assert intersperse([-7], 9) == [-7]


def test_intersperse_two_elements():
    assert intersperse([1, 2], 0) == [1, 0, 2]


def test_intersperse_two_elements_zero_values():
    assert intersperse([0, 0], 0) == [0, 0, 0]


def test_intersperse_negative_delimeter():
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_intersperse_duplicates_preserved():
    assert intersperse([2, 2, 2, 2], 7) == [2, 7, 2, 7, 2, 7, 2]


def test_intersperse_does_not_mutate_input():
    numbers = [1, 2, 3]
    result = intersperse(numbers, 0)
    assert result == [1, 0, 2, 0, 3]
    assert numbers == [1, 2, 3]


def test_intersperse_returns_new_list():
    numbers = [1, 2]
    result = intersperse(numbers, 0)
    assert result is not numbers
