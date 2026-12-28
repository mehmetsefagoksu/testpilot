from solution import *


def test_docstring_example1():
    assert get_row([
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_docstring_example2():
    assert get_row([], 1) == []


def test_docstring_example3():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_x_not_found():
    assert get_row([[1, 2], [3, 4]], 99) == []


def test_empty_inner_lists():
    assert get_row([[], [], []], 1) == []


def test_x_equals_zero():
    assert get_row([[0, 1], [0, 0]], 0) == [(0, 0), (1, 1), (1, 0)]


def test_negative_x():
    assert get_row([[-1, 2], [-1, -3, -1]], -1) == [(0, 0), (1, 2), (1, 0)]


def test_all_same_values():
    assert get_row([[5, 5], [5]], 5) == [(0, 1), (0, 0), (1, 0)]


def test_ragged_rows_descending_order_within_row():
    assert get_row([[1], [1, 1, 1], [], [1]], 1) == [
        (0, 0), (1, 2), (1, 1), (1, 0), (3, 0)
    ]


def test_single_row_multiple_matches():
    assert get_row([[7, 8, 7, 9, 7]], 7) == [(0, 4), (0, 2), (0, 0)]


def test_single_element_match():
    assert get_row([[42]], 42) == [(0, 0)]


def test_single_element_no_match():
    assert get_row([[42]], 41) == []


def test_returns_list_not_tuple():
    result = get_row([[1]], 1)
    assert isinstance(result, list)
    assert all(isinstance(t, tuple) for t in result)


def test_original_list_not_mutated():
    lst = [[1, 2, 1], [1]]
    get_row(lst, 1)
    assert lst == [[1, 2, 1], [1]]
