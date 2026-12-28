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
    assert get_row(data, 9) == []

def test_get_row_multiple_in_same_row():
    data = [
        [5, 1, 5, 2, 5]
    ]
    # Row 0, occurrences of 5 are at columns 0, 2, 4.
    # Sorted by column descending: 4, 2, 0.
    assert get_row(data, 5) == [(0, 4), (0, 2), (0, 0)]

def test_get_row_ragged_rows_sorting():
    data = [
        [1, 1],
        [1],
        [1, 1, 1]
    ]
    # Row 0: (0, 1), (0, 0)
    # Row 1: (1, 0)
    # Row 2: (2, 2), (2, 1), (2, 0)
    expected = [
        (0, 1), (0, 0),
        (1, 0),
        (2, 2), (2, 1), (2, 0)
    ]
    assert get_row(data, 1) == expected
