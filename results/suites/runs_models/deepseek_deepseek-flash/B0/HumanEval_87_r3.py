from solution import *


def test_docstring_example_main():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_docstring_example_empty_list():
    assert get_row([], 1) == []


def test_docstring_example_jagged():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_no_occurrences():
    assert get_row([[1, 2], [3, 4]], 5) == []


def test_only_empty_rows():
    assert get_row([[], [], []], 1) == []


def test_single_element_matrix_found():
    assert get_row([[7]], 7) == [(0, 0)]


def test_single_element_matrix_not_found():
    assert get_row([[7]], 8) == []


def test_all_elements_match_single_row():
    assert get_row([[5, 5, 5]], 5) == [(0, 2), (0, 1), (0, 0)]


def test_all_elements_match_multiple_rows():
    assert get_row([[2, 2], [2, 2]], 2) == [(0, 1), (0, 0), (1, 1), (1, 0)]


def test_rows_sorted_ascending_columns_descending():
    lst = [
        [0, 3, 0, 3],
        [3],
        [1, 2, 3, 4, 3],
        [],
        [3, 3, 3],
    ]
    assert get_row(lst, 3) == [
        (0, 3),
        (0, 1),
        (1, 0),
        (2, 4),
        (2, 2),
        (4, 2),
        (4, 1),
        (4, 0),
    ]


def test_negative_value_found():
    lst = [[1, -1, 2], [-1, -1], [3, 4]]
    assert get_row(lst, -1) == [(0, 1), (1, 1), (1, 0)]


def test_zero_value():
    lst = [[0, 1, 0], [], [1, 0]]
    assert get_row(lst, 0) == [(0, 2), (0, 0), (2, 1)]


def test_empty_rows_interspersed():
    lst = [[], [1, 2], [], [], [2, 1], []]
    assert get_row(lst, 1) == [(1, 0), (4, 1)]


def test_target_only_in_last_row_with_many_columns():
    lst = [[1, 2], [3], [9, 8, 7, 9]]
    assert get_row(lst, 9) == [(2, 3), (2, 0)]


def test_input_not_mutated():
    lst = [[1, 2, 1], [1]]
    original = [row[:] for row in lst]
    get_row(lst, 1)
    assert lst == original


def test_different_target_values_same_list():
    lst = [[1, 2, 3], [3, 2, 1]]
    assert get_row(lst, 2) == [(0, 1), (1, 1)]
    assert get_row(lst, 3) == [(0, 2), (1, 0)]
    assert get_row(lst, 1) == [(0, 0), (1, 2)]
