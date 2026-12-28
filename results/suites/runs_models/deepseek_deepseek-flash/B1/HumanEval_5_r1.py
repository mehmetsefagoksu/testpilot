from solution import *


def test_intersperse_empty():
    assert intersperse([], 4) == []


def test_intersperse_single_element():
    assert intersperse([1], 4) == [1]


def test_intersperse_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_intersperse_docstring_example():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_intersperse_long_list():
    assert intersperse([1, 2, 3, 4, 5], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5]


def test_intersperse_delimeter_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_intersperse_with_negatives():
    assert intersperse([-1, -2, -3], -5) == [-1, -5, -2, -5, -3]


def test_intersperse_mixed_values():
    assert intersperse([0, -1, 5, 0], -1) == [0, -1, -1, -1, 5, -1, 0]


def test_intersperse_duplicate_elements():
    assert intersperse([7, 7, 7], 7) == [7, 7, 7, 7, 7]


def test_intersperse_empty_with_zero_delimeter():
    assert intersperse([], 0) == []


def test_intersperse_single_element_negative():
    assert intersperse([-9], 3) == [-9]


def test_intersperse_does_not_mutate_input():
    original = [1, 2, 3]
    result = intersperse(original, 4)
    assert original == [1, 2, 3]
    assert result is not original


def test_intersperse_result_length():
    assert len(intersperse([1, 2, 3, 4], 9)) == 7
    assert len(intersperse([5], 9)) == 1
    assert len(intersperse([], 9)) == 0
