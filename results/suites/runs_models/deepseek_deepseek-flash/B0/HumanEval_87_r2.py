import pytest
from solution import *

def test_get_row_example():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1]
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_get_row_empty():
    assert get_row([], 1) == []

def test_get_row_empty_rows():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

def test_get_row_not_found():
    assert get_row([[1, 2], [3, 4]], 5) == []
    assert get_row([[], []], 0) == []

def test_get_row_zero():
    lst = [[0, 1, 0], [0], [1, 0]]
    assert get_row(lst, 0) == [(0, 2), (0, 0), (1, 0), (2, 1)]

def test_get_row_negative():
    lst = [[-1, 2, -1], [-1], [3]]
    assert get_row(lst, -1) == [(0, 2), (0, 0), (1, 0)]

def test_get_row_all_rows_same_columns_descending():
    lst = [[2, 2, 2], [2]]
    assert get_row(lst, 2) == [(0, 2), (0, 1), (0, 0), (1, 0)]

def test_get_row_single_element():
    assert get_row([[7]], 7) == [(0, 0)]
    assert get_row([[7]], 8) == []

def test_get_row_rows_order_preserved():
    lst = [[9], [], [9, 1, 9], [9]]
    assert get_row(lst, 9) == [(0, 0), (2, 2), (2, 0), (3, 0)]

def test_get_row_does_not_match_type_coercion():
    lst = [["1", 1], [True, 0]]
    assert get_row(lst, 1) == [(0, 1)]
    assert get_row(lst, 0) == [(1, 1)]

def test_get_row_no_rows_at_all():
    assert get_row([], 0) == []
