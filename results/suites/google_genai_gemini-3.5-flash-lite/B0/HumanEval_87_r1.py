from solution import *

def test_example_1():
    lst = [
      [1, 2, 3, 4, 5, 6],
      [1, 2, 3, 4, 1, 6],
      [1, 2, 3, 4, 5, 1]
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_empty():
    assert get_row([], 1) == []

def test_example_nested_empty():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

def test_element_not_found():
    lst = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    assert get_row(lst, 99) == []

def test_multiple_in_same_row_descending_column_sort():
    lst = [
        [7, 7, 7, 7]
    ]
    # Row 0, columns 0, 1, 2, 3 should be sorted by column descending -> (0, 3), (0, 2), (0, 1), (0, 0)
    assert get_row(lst, 7) == [(0, 3), (0, 2), (0, 1), (0, 0)]

def test_rows_sorted_ascending():
    lst = [
        [5],
        [],
        [5],
        [5, 5]
    ]
    # Row 0: (0, 0)
    # Row 1: none
    # Row 2: (2, 0)
    # Row 3: (3, 1), (3, 0)
    assert get_row(lst, 5) == [(0, 0), (2, 0), (3, 1), (3, 0)]

def test_negative_numbers_and_zeros():
    lst = [
        [0, -1, 0],
        [-1, 0, -1]
    ]
    assert get_row(lst, 0) == [(0, 2), (0, 0), (1, 1)]
    assert get_row(lst, -1) == [(0, 1), (1, 2), (1, 0)]
