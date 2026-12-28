from solution import get_row

def test_example_1():
    matrix = [
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ]
    assert get_row(matrix, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_2():
    assert get_row([], 1) == []

def test_example_3():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

def test_empty_rows():
    assert get_row([[], [], []], 1) == []

def test_not_found():
    assert get_row([[1, 2], [3, 4]], 5) == []

def test_row_column_sorting_and_multiple():
    # Multiple occurrences in the same row should be sorted by column descending.
    # Different rows sorted by row ascending.
    lst = [
        [5, 1, 5],
        [2, 2],
        [5, 5, 5]
    ]
    # row 0: cols 0, 2 match 5 -> sorted descending by col: (0, 2), (0, 0)
    # row 1: no match
    # row 2: cols 0, 1, 2 match 5 -> sorted descending by col: (2, 2), (2, 1), (2, 0)
    # Total sorted by row ascending: [(0, 2), (0, 0), (2, 2), (2, 1), (2, 0)]
    assert get_row(lst, 5) == [(0, 2), (0, 0), (2, 2), (2, 1), (2, 0)]
