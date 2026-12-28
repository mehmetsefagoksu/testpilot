from solution import intersperse


def test_intersperse_empty_list():
    assert intersperse([], 4) == []
    assert intersperse([], 0) == []
    assert intersperse([], -1) == []


def test_intersperse_single_element():
    assert intersperse([1], 4) == [1]
    assert intersperse([42], 0) == [42]
    assert intersperse([-5], 99) == [-5]


def test_intersperse_two_elements():
    assert intersperse([1, 2], 4) == [1, 4, 2]
    assert intersperse([10, 20], 0) == [10, 0, 20]
    assert intersperse([-1, -2], -3) == [-1, -3, -2]


def test_intersperse_multiple_elements():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]
    assert intersperse([5, 6, 7, 8], 9) == [5, 9, 6, 9, 7, 9, 8]


def test_intersperse_zero_and_negative_delimeter():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_intersperse_zero_and_negative_numbers():
    assert intersperse([0, 0, 0], 1) == [0, 1, 0, 1, 0]
    assert intersperse([-1, -2, -3], 5) == [-1, 5, -2, 5, -3]
