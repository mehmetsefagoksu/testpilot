from solution import *


def test_empty_list():
    assert intersperse([], 4) == []


def test_empty_list_with_zero_delimiter():
    assert intersperse([], 0) == []


def test_docstring_example():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_single_element():
    assert intersperse([1], 4) == [1]


def test_single_element_zero_delimiter():
    assert intersperse([5], 0) == [5]


def test_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_negatives():
    assert intersperse([-1, -2, -3], -9) == [-1, -9, -2, -9, -3]


def test_negative_delimiter_with_positives():
    assert intersperse([1, 2], -1) == [1, -1, 2]


def test_zero_delimiter():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_delimiter_equals_elements():
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


def test_long_list():
    assert intersperse([1, 2, 3, 4, 5, 6], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6]


def test_mixed_values():
    assert intersperse([0, -1, 7], 3) == [0, 3, -1, 3, 7]


def test_does_not_mutate_input():
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]


def test_result_length():
    assert len(intersperse([1, 2, 3, 4], 9)) == 7
    assert len(intersperse([1], 9)) == 1
    assert len(intersperse([], 9)) == 0
