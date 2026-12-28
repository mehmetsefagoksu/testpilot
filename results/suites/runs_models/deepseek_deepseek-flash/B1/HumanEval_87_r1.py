import pytest

from solution import *


def test_docstring_example_1():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_docstring_example_empty_list():
    assert get_row([], 1) == []


def test_docstring_example_ragged_rows():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_value_not_present():
    assert get_row([[1, 2], [3, 4]], 99) == []


def test_empty_rows_return_empty():
    assert get_row([[], [], []], 1) == []


def test_single_element_match():
    assert get_row([[5]], 5) == [(0, 0)]


def test_single_element_no_match():
    assert get_row([[5]], 4) == []


def test_all_elements_match_single_row():
    assert get_row([[7, 7, 7, 7]], 7) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_all_elements_match_multiple_rows():
    lst = [[1, 1], [1, 1, 1], [1]]
    assert get_row(lst, 1) == [
        (0, 1), (0, 0),
        (1, 2), (1, 1), (1, 0),
        (2, 0),
    ]


def test_rows_in_ascending_order_columns_descending():
    lst = [
        [0, 3, 0, 3],
        [3, 0, 3],
        [0, 0, 0, 3, 3],
    ]
    assert get_row(lst, 3) == [(0, 3), (0, 1), (1, 2), (1, 0), (2, 4), (2, 3)]


def test_ragged_rows_with_first_row_empty():
    lst = [[], [2, 2], [], [2], [], [2, 2, 2]]
    assert get_row(lst, 2) == [(1, 1), (1, 0), (3, 0), (5, 2), (5, 1), (5, 0)]


def test_value_only_in_last_row():
    lst = [[1, 2], [3, 4], [5, 6, 7]]
    assert get_row(lst, 7) == [(2, 2)]


def test_negative_target_value():
    lst = [[-1, 0, -1], [1, -1]]
    assert get_row(lst, -1) == [(0, 2), (0, 0), (1, 1)]


def test_zero_target_value():
    lst = [[0, 1], [0, 0], [2, 0, 3]]
    assert get_row(lst, 0) == [(0, 0), (1, 1), (1, 0), (2, 1)]


def test_row_index_resets_per_row():
    # column indices are per-row, not global
    lst = [[9], [8, 9], [7, 8, 9], [6, 7, 8, 9]]
    assert get_row(lst, 9) == [(0, 0), (1, 1), (2, 2), (3, 3)]


def test_result_contains_only_tuples():
    result = get_row([[1, 2], [2, 1]], 2)
    assert result == [(0, 1), (1, 0)]
    assert all(isinstance(item, tuple) for item in result)
    assert all(len(item) == 2 for item in result)


def test_larger_grid_pattern():
    lst = [[i * 4 + j for j in range(4)] for i in range(5)]
    # value 4 appears at row 1, col 0 only in this pattern
    assert get_row(lst, 4) == [(1, 0)]
    # value 3 appears at row 0, col 3
    assert get_row(lst, 3) == [(0, 3)]
    # value 18 -> 18 // 4 == 4, 18 % 4 == 2
    assert get_row(lst, 18) == [(4, 2)]
    # value 100 not present
    assert get_row(lst, 100) == []
