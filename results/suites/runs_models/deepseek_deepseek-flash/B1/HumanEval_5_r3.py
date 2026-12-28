from solution import *


def test_empty_list():
    assert intersperse([], 4) == []


def test_single_element():
    assert intersperse([1], 4) == [1]


def test_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_three_elements():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_longer_list():
    assert intersperse([1, 2, 3, 4, 5], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5]


def test_zero_delimiter():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_negative_delimiter():
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_negative_numbers():
    assert intersperse([-1, -2, -3], -5) == [-1, -5, -2, -5, -3]


def test_all_zeros():
    assert intersperse([0, 0, 0], 0) == [0, 0, 0, 0, 0]


def test_empty_list_with_zero_delimiter():
    assert intersperse([], 0) == []


def test_single_element_with_zero_delimiter():
    assert intersperse([7], 0) == [7]


def test_delimiter_equals_elements():
    assert intersperse([2, 2, 2], 2) == [2, 2, 2, 2, 2]


def test_input_not_modified():
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]


def test_result_length():
    numbers = [1, 2, 3, 4, 5, 6]
    assert len(intersperse(numbers, 9)) == 2 * len(numbers) - 1


def test_single_element_length():
    assert len(intersperse([42], 9)) == 1


def test_empty_length():
    assert len(intersperse([], 9)) == 0


def test_two_elements_negative():
    assert intersperse([-1, -2], -3) == [-1, -3, -2]


def test_repeated_calls():
    numbers = [1, 2, 3]
    assert intersperse(numbers, 4) == [1, 4, 2, 4, 3]
    assert intersperse(numbers, 4) == [1, 4, 2, 4, 3]
