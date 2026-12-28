from solution import *


def test_example_1():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_example_2_empty():
    assert get_row([], 1) == []


def test_example_3():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_no_match():
    assert get_row([[1, 2, 3], [4, 5, 6]], 9) == []


def test_only_empty_rows():
    assert get_row([[], [], []], 1) == []


def test_single_row_multiple_matches_descending_columns():
    assert get_row([[5, 1, 1, 1, 5]], 1) == [(0, 3), (0, 2), (0, 1)]


def test_single_element_match():
    assert get_row([[7]], 7) == [(0, 0)]


def test_all_matches_square():
    lst = [[2, 2], [2, 2]]
    assert get_row(lst, 2) == [(0, 1), (0, 0), (1, 1), (1, 0)]


def test_zero_and_negative():
    lst = [[0, -1, 0], [-1, 0], [0]]
    assert get_row(lst, 0) == [(0, 2), (0, 0), (1, 1), (2, 0)]
    assert get_row(lst, -1) == [(0, 1), (1, 0)]


def test_rows_ascending_order_mixed_empties():
    lst = [[], [3, 3], [], [], [3], [3, 3, 3]]
    assert get_row(lst, 3) == [(1, 1), (1, 0), (4, 0), (5, 2), (5, 1), (5, 0)]


def test_ragged_rows():
    lst = [[1], [], [1, 1], [], []]
    assert get_row(lst, 1) == [(0, 0), (2, 1), (2, 0)]


def test_returns_new_list_each_call():
    lst = [[1, 2], [2, 1]]
    first = get_row(lst, 2)
    second = get_row(lst, 1)
    assert first == [(0, 1), (1, 0)]
    assert second == [(0, 0), (1, 1)]
