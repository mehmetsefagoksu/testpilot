from solution import intersperse


def test_empty_list():
    assert intersperse([], 4) == []


def test_single_element_list():
    assert intersperse([1], 4) == [1]
    assert intersperse([42], 0) == [42]


def test_two_elements_list():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_multiple_elements_list():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_negative_numbers_and_delimiter():
    assert intersperse([-1, -2, -3], -9) == [-1, -9, -2, -9, -3]


def test_zeros():
    assert intersperse([0, 0, 0], 0) == [0, 0, 0, 0, 0]


def test_mixed_numbers_and_delimiter():
    assert intersperse([5, 10, 15], 0) == [5, 0, 10, 0, 15]
    assert intersperse([100, 200], -1) == [100, -1, 200]
