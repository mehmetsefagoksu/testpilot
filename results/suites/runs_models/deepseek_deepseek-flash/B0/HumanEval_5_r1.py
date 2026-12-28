from solution import *


def test_empty_list():
    assert intersperse([], 4) == []
    assert intersperse([], 0) == []
    assert intersperse([], -1) == []


def test_single_element():
    assert intersperse([1], 4) == [1]
    assert intersperse([0], 0) == [0]
    assert intersperse([-5], 100) == [-5]


def test_docstring_examples():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]
    assert intersperse([-1, -2], 0) == [-1, 0, -2]


def test_multiple_elements():
    assert intersperse([1, 2, 3, 4], 0) == [1, 0, 2, 0, 3, 0, 4]
    assert intersperse([10, 20, 30, 40, 50], -3) == [10, -3, 20, -3, 30, -3, 40, -3, 50]


def test_negative_delimiter():
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_zero_delimiter():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_negative_numbers():
    assert intersperse([-1, -2, -3], -9) == [-1, -9, -2, -9, -3]


def test_duplicates_are_preserved():
    assert intersperse([5, 5, 5], 5) == [5, 5, 5, 5, 5]


def test_input_not_modified():
    numbers = [1, 2, 3]
    original = numbers[:]
    intersperse(numbers, 4)
    assert numbers == original


def test_does_not_mutate_or_reuse_output():
    result1 = intersperse([1, 2], 9)
    result2 = intersperse([3, 4], 9)
    assert result1 == [1, 9, 2]
    assert result2 == [3, 9, 4]
    assert result1 is not result2


def test_large_list_length():
    numbers = list(range(10))
    result = intersperse(numbers, -1)
    assert len(result) == 2 * len(numbers) - 1
    assert result[::2] == numbers
    assert result[1::2] == [-1] * 9
