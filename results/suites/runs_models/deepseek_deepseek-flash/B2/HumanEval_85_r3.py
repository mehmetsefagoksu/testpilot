from solution import *


def test_docstring_example():
    assert add([4, 2, 6, 7]) == 2


def test_single_element_list():
    assert add([3]) == 0
    assert add([4]) == 0


def test_two_elements_even_at_odd_index():
    assert add([1, 4]) == 4
    assert add([4, 3]) == 0


def test_no_even_elements_at_odd_indices():
    assert add([1, 3, 5, 7]) == 0


def test_multiple_even_elements_at_odd_indices():
    assert add([1, 2, 3, 4, 5, 6]) == 12
    assert add([0, 2, 0, 4, 0, 6, 0]) == 12


def test_odd_indices_odd_values_skipped():
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_negatives_and_zero():
    assert add([1, -2, 3, 0]) == -2
    assert add([-1, -4, -3]) == -4
    assert add([0, 0]) == 0


def test_returns_int():
    result = add([4, 2, 6, 7])
    assert isinstance(result, int)
    assert result == 2


def test_long_list():
    assert add(list(range(10))) == 0
    assert add([0, 2, 0, 4, 0, 6, 0, 8]) == 20
