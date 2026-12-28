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

def test_no_match():
    assert get_row([[1, 2], [3, 4]], 5) == []

def test_empty_rows():
    assert get_row([[], [], []], 1) == []

def test_row_sorting_and_column_descending():
    # Multiple occurrences in same row should be sorted by column descending
    # Different rows should be sorted by row ascending
    matrix = [
        [5, 1, 5, 2],
        [3, 5],
        [5, 5, 5]
    ]
    # Row 0: 5 at cols 0, 2 -> sorted descending by col: (0, 2), (0, 0)
    # Row 1: 5 at col 1 -> (1, 1)
    # Row 2: 5 at cols 0, 1, 2 -> sorted descending by col: (2, 2), (2, 1), (2, 0)
    # Combined with row ascending:
    expected = [(0, 2), (0, 0), (1, 1), (2, 2), (2, 1), (2, 0)]
    assert get_row(matrix, 5) == expected
