from solution import *


def test_example_from_docstring():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_empty_list():
    assert get_row([], 1) == []


def test_empty_rows_and_single_match():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_no_match():
    assert get_row([[1, 2], [3, 4]], 5) == []


def test_all_empty_rows():
    assert get_row([[], [], []], 1) == []


def test_value_not_found_in_empty_rows():
    assert get_row([[], [1], [2, 3]], 4) == []


def test_negative_values():
    assert get_row([[-1, 2, -1], [3], [-1]], -1) == [(0, 2), (0, 0), (2, 0)]


def test_zeros():
    assert get_row([[0, 0], [], [1, 0, 0]], 0) == [(0, 1), (0, 0), (2, 2), (2, 1)]


def test_single_row_multiple_matches_descending_columns():
    assert get_row([[7, 7, 7, 7]], 7) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_single_column_multiple_rows_ascending_rows():
    assert get_row([[5], [5], [5]], 5) == [(0, 0), (1, 0), (2, 0)]


def test_ragged_rows_order():
    lst = [
        [1],
        [1, 1, 1],
        [],
        [1, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 2), (1, 1), (1, 0), (3, 1), (3, 0)]


def test_every_element_matches():
    lst = [[2, 2], [2], [2, 2, 2]]
    assert get_row(lst, 2) == [(0, 1), (0, 0), (1, 0), (2, 2), (2, 1), (2, 0)]


def test_mixed_types_not_equal_to_x():
    lst = [[1, "1", 1.0], ["a", None]]
    assert get_row(lst, 1) == [(0, 0)]
    assert get_row(lst, "1") == [(0, 1)]
    assert get_row(lst, 1.0) == [(0, 2)]
    assert get_row(lst, None) == [(1, 1)]


def test_no_mutation_of_input():
    lst = [[1, 2, 1], [1]]
    original = [row[:] for row in lst]
    result = get_row(lst, 1)
    assert lst == original
    assert result == [(0, 2), (0, 0), (1, 0)]


def test_bools_equal_to_int():
    # Python treats True == 1 and False == 0
    lst = [[True, False], [1, 0]]
    assert get_row(lst, 1) == [(0, 0), (1, 0)]
    assert get_row(lst, 0) == [(0, 1), (1, 1)]
