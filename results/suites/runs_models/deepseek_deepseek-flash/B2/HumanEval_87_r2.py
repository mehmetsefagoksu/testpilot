from solution import *


def test_docstring_examples():
    assert get_row([
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
    assert get_row([], 1) == []
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_empty_list():
    assert get_row([], 1) == []
    assert get_row([], 0) == []


def test_all_empty_rows():
    assert get_row([[], [], []], 1) == []


def test_no_match():
    assert get_row([[1, 2, 3], [4, 5, 6]], 7) == []
    assert get_row([[1, 2, 3]], 0) == []


def test_single_element_match():
    assert get_row([[5]], 5) == [(0, 0)]
    assert get_row([[5]], 6) == []


def test_multiple_matches_in_one_row():
    assert get_row([[3, 1, 3, 3, 1]], 3) == [(0, 3), (0, 2), (0, 0)]
    assert get_row([[1, 1, 1]], 1) == [(0, 2), (0, 1), (0, 0)]


def test_all_same_values():
    assert get_row([[2, 2], [2], [2, 2, 2]], 2) == [
        (0, 1), (0, 0), (1, 0), (2, 2), (2, 1), (2, 0)
    ]


def test_row_ordering_ascending():
    assert get_row([[9], [9, 9], [9]], 9) == [(0, 0), (1, 1), (1, 0), (2, 0)]


def test_negative_values():
    assert get_row([[-1, 0, -1], [0, -1]], -1) == [(0, 2), (0, 0), (1, 1)]
    assert get_row([[-1, 0, -1], [0, -1]], 0) == [(0, 1), (1, 0)]


def test_zero_value():
    assert get_row([[0, 0], [0]], 0) == [(0, 1), (0, 0), (1, 0)]


def test_ragged_rows_with_matches_at_edges():
    assert get_row([[1], [1, 1], [2, 2, 1]], 1) == [(0, 0), (1, 1), (1, 0), (2, 2)]


def test_leading_empty_rows():
    assert get_row([[], [], [4, 4], []], 4) == [(2, 1), (2, 0)]


def test_strings_not_matched_by_int():
    assert get_row([["1", 1], [1, "1"]], 1) == [(0, 1), (1, 0)]
