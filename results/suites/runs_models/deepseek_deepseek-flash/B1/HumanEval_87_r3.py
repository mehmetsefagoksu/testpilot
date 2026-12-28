from solution import *


def test_docstring_example_first():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_docstring_example_empty_list():
    assert get_row([], 1) == []


def test_docstring_example_ragged():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_empty_rows_only():
    assert get_row([[], [], []], 0) == []


def test_value_not_present():
    assert get_row([[1, 2, 3], [4, 5, 6]], 7) == []


def test_single_element_match():
    assert get_row([[5]], 5) == [(0, 0)]


def test_single_element_no_match():
    assert get_row([[5]], 4) == []


def test_all_elements_match():
    assert get_row([[2, 2], [2]], 2) == [(0, 1), (0, 0), (1, 0)]


def test_single_row_columns_descending():
    assert get_row([[1, 2, 2, 3, 2]], 2) == [(0, 4), (0, 2), (0, 1)]


def test_multiple_rows_ordered_by_row_ascending():
    lst = [[0, 1], [1, 0], [1, 1]]
    assert get_row(lst, 1) == [(0, 1), (1, 0), (2, 1), (2, 0)]


def test_negative_values():
    lst = [[-1, 2, -1], [3, -1]]
    assert get_row(lst, -1) == [(0, 2), (0, 0), (1, 1)]


def test_zero_value():
    lst = [[0, 1], [0, 0]]
    assert get_row(lst, 0) == [(0, 0), (1, 1), (1, 0)]


def test_ragged_rows_with_long_tail():
    lst = [[10], [10, 20, 10], [], [10, 30]]
    assert get_row(lst, 10) == [(0, 0), (1, 2), (1, 0), (3, 0)]


def test_returns_list_of_tuples():
    result = get_row([[9, 9]], 9)
    assert result == [(0, 1), (0, 0)]
    assert all(isinstance(t, tuple) for t in result)
    assert isinstance(result, list)


def test_output_sorted_by_row_then_column_desc():
    lst = [[7, 7, 7], [7], [8, 7, 8, 7]]
    result = get_row(lst, 7)
    assert result == [(0, 2), (0, 1), (0, 0), (1, 0), (2, 3), (2, 1)]
    assert result == sorted(result, key=lambda t: (t[0], -t[1]))


def test_input_not_mutated():
    lst = [[1, 2], [2, 1]]
    snapshot = [row[:] for row in lst]
    get_row(lst, 1)
    assert lst == snapshot


def test_no_matches_in_long_row():
    assert get_row([[1, 2, 3, 4]], 99) == []
