from solution import *


def test_docstring_example():
    assert add([4, 2, 6, 7]) == 2


def test_single_element_list():
    # No odd indices at all
    assert add([5]) == 0
    assert add([0]) == 0
    assert add([-4]) == 0


def test_two_elements():
    # Only index 1 qualifies
    assert add([1, 2]) == 2
    assert add([1, 3]) == 0
    assert add([2, 4]) == 4
    assert add([0, 0]) == 0


def test_all_even_at_odd_indices():
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_no_even_at_odd_indices():
    assert add([1, 1, 1, 1, 1, 1]) == 0


def test_even_at_even_indices_ignored():
    assert add([2, 3]) == 0
    assert add([8, 1, 4, 3]) == 0


def test_negatives():
    assert add([1, -2, 3, -4]) == -6
    assert add([1, -3, 3, -5]) == 0
    assert add([0, -2]) == -2


def test_zero_at_odd_index():
    assert add([1, 0, 1, 0]) == 0
    assert add([1, 0, 1, 2]) == 2


def test_odd_length_list():
    assert add([1, 2, 3, 4, 5]) == 6
    assert add([1, 2, 3]) == 2


def test_even_length_list():
    assert add([1, 2, 3, 4]) == 6


def test_mixed_large_values():
    assert add([10, 100, 20, 200, 30, 300]) == 600


def test_result_is_int():
    result = add([4, 2, 6, 7])
    assert isinstance(result, int)


def test_empty_like_no_sum():
    # even though docstring says non-empty, empty list returns 0
    assert add([]) == 0
