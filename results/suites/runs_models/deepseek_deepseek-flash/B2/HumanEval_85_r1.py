from solution import *


def test_example():
    assert add([4, 2, 6, 7]) == 2


def test_single_element():
    assert add([1]) == 0
    assert add([2]) == 0


def test_no_odd_indices():
    assert add([1, 2]) == 2
    assert add([1, 3]) == 0


def test_multiple_even_at_odd_indices():
    assert add([1, 2, 3, 4, 5, 6]) == 12
    assert add([0, 1, 0, 2, 0, 4]) == 6


def test_only_last_odd_index_used():
    # index 3 exists, index 4 ignored
    assert add([1, 1, 1, 2, 3]) == 2


def test_negatives():
    assert add([1, -2, 3, -4]) == -6
    assert add([1, -3, 3, -5]) == 0


def test_zeros():
    assert add([1, 0, 1, 0]) == 0
    assert add([0, 0]) == 0


def test_even_at_even_indices_ignored():
    assert add([2, 1, 4, 3, 6]) == 0


def test_empty():
    assert add([]) == 0
