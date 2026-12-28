import pytest
from solution import get_row

def test_example_1():
    lst = [
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_empty():
    assert get_row([], 1) == []

def test_example_3():
    lst = [[], [1], [1, 2, 3]]
    assert get_row(lst, 3) == [(2, 2)]

def test_not_found():
    assert get_row([[1, 2], [3, 4]], 5) == []

def test_empty_rows():
    lst = [[], [], []]
    assert get_row(lst, 1) == []

def test_sorting_order():
    # Multiple occurrences in the same row should be sorted by column descending
    lst = [
        [5, 5, 5],
        [5]
    ]
    # row 0: cols 2, 1, 0 -> (0, 2), (0, 1), (0, 0)
    # row 1: col 0 -> (1, 0)
    assert get_row(lst, 5) == [(0, 2), (0, 1), (0, 0), (1, 0)]
