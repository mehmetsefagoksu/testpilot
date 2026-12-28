from solution import intersperse


def test_intersperse_empty_list():
    assert intersperse([], 4) == []


def test_intersperse_single_element():
    assert intersperse([1], 4) == [1]


def test_intersperse_multiple_elements():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_intersperse_negative_numbers():
    assert intersperse([-1, -2, -3], 0) == [-1, 0, -2, 0, -3]


def test_intersperse_different_delimeter():
    assert intersperse([10, 20], 99) == [10, 99, 20]
