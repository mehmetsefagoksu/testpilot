from solution import intersperse


def test_empty_list():
    assert intersperse([], 4) == []


def test_single_element():
    assert intersperse([1], 4) == [1]


def test_two_elements():
    assert intersperse([10, 20], 99) == [10, 99, 20]


def test_multiple_elements():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_negative_numbers_and_delimiter():
    assert intersperse([-1, -2, -3], 0) == [-1, 0, -2, 0, -3]


def test_zero_elements_and_zero_delimiter():
    assert intersperse([], 0) == []


def test_duplicate_elements():
    assert intersperse([5, 5, 5], 1) == [5, 1, 5, 1, 5]
