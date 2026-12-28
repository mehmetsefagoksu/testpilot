from solution import intersperse


def test_empty_list():
    assert intersperse([], 4) == []


def test_single_element():
    assert intersperse([1], 4) == [1]


def test_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_multiple_elements():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_negative_numbers_and_delimiter():
    assert intersperse([-1, -2, -3], -4) == [-1, -4, -2, -4, -3]


def test_zero_delimiter():
    assert intersperse([10, 20], 0) == [10, 0, 20]
