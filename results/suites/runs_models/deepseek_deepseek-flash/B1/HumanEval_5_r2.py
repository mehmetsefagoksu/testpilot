from solution import *


def test_empty_list():
    assert intersperse([], 4) == []


def test_single_element():
    assert intersperse([1], 4) == [1]


def test_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_docstring_example():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_longer_list():
    assert intersperse([1, 2, 3, 4, 5], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5]


def test_negative_values_and_delimiter():
    assert intersperse([-1, -2, -3], -9) == [-1, -9, -2, -9, -3]


def test_zeros():
    assert intersperse([0, 0, 0], 0) == [0, 0, 0, 0, 0]


def test_delimiter_equals_elements():
    assert intersperse([5, 5, 5], 5) == [5, 5, 5, 5, 5]


def test_boundary_int_values():
    assert intersperse([-2**31, 2**31 - 1], 0) == [-2**31, 0, 2**31 - 1]


def test_input_list_not_mutated():
    numbers = [1, 2, 3]
    result = intersperse(numbers, 4)
    assert numbers == [1, 2, 3]
    assert result is not numbers


def test_result_length():
    numbers = [1, 2, 3, 4]
    result = intersperse(numbers, 9)
    assert len(result) == 2 * len(numbers) - 1


def test_single_element_no_delimiter():
    assert intersperse([7], -100) == [7]
