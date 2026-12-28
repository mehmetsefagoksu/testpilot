import pytest
from solution import get_row

def test_get_row_example_1():
    data = [
      [1, 2, 3, 4, 5, 6],
      [1, 2, 3, 4, 1, 6],
      [1, 2, 3, 4, 5, 1]
    ]
    assert get_row(data, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_get_row_empty_list():
    assert get_row([], 1) == []

def test_get_row_example_3():
    data = [[], [1], [1, 2, 3]]
    assert get_row(data, 3) == [(2, 2)]

def test_get_row_not_found():
    data = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    assert get_row(data, 7) == []

def test_get_row_multiple_in_same_row():
    # Row 0 has 5 at index 1 and index 3.
    # Sorted by row ascending, then column descending: (0, 3) then (0, 1).
    data = [
        [5, 5, 2, 5],
        [1, 5]
    ]
    assert get_row(data, 5) == [(0, 3), (0, 1), (0, 0), (1, 1)]

def test_get_row_ragged_matrix():
    data = [
        [1],
        [2, 1],
        [3, 4, 1, 1]
    ]
    # Row 0: (0, 0)
    # Row 1: (1, 1)
    # Row 2: (2, 3), (2, 2)
    assert get_row(data, 1) == [(0, 0), (1, 1), (2, 3), (2, 2)]
