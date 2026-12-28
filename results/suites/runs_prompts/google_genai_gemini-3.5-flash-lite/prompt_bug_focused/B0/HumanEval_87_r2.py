from solution import *

def test_example_1():
    lst = [
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_empty():
    assert get_row([], 1) == []

def test_example_jagged():
    lst = [[], [1], [1, 2, 3]]
    assert get_row(lst, 3) == [(2, 2)]

def test_no_matches():
    lst = [
        [1, 2],
        [3, 4]
    ]
    assert get_row(lst, 5) == []

def test_empty_rows_only():
    lst = [[], [], []]
    assert get_row(lst, 1) == []

def test_sorting_order_same_row():
    # Multiple occurrences in the same row should be sorted by column in descending order
    lst = [
        [9, 5, 9, 2, 9]
    ]
    # Indices of 9 are 0, 2, 4. Descending order of columns: (0, 4), (0, 2), (0, 0)
    assert get_row(lst, 9) == [(0, 4), (0, 2), (0, 0)]

def test_sorting_order_multiple_rows():
    # Rows in ascending order, columns within the same row in descending order
    lst = [
        [7, 7],
        [7],
        [7, 7, 7]
    ]
    expected = [
        (0, 1), (0, 0),
        (1, 0),
        (2, 2), (2, 1), (2, 0)
    ]
    assert get_row(lst, 7) == expected

def test_single_element_matrix():
    lst = [[42]]
    assert get_row(lst, 42) == [(0, 0)]
    assert get_row(lst, 0) == []
