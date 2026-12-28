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

def test_get_row_sorting_rules():
    # Row 0: multiple occurrences, should sort by column descending -> (0, 2), (0, 0)
    # Row 1: single occurrence -> (1, 1)
    # Row 2: multiple occurrences, should sort by column descending -> (2, 3), (2, 0)
    # Rows should be sorted in ascending order (0, then 1, then 2)
    data = [
        [5, 2, 5],
        [1, 5, 3],
        [5, 2, 3, 5]
    ]
    expected = [(0, 2), (0, 0), (1, 1), (2, 3), (2, 0)]
    assert get_row(data, 5) == expected

def test_get_row_jagged_rows_with_empty():
    data = [
        [],
        [1, 2, 1],
        [],
        [1]
    ]
    # Row 0: no elements
    # Row 1: (1, 2) and (1, 0) -> sorted descending by col: (1, 2), (1, 0)
    # Row 2: no elements
    # Row 3: (3, 0)
    expected = [(1, 2), (1, 0), (3, 0)]
    assert get_row(data, 1) == expected
