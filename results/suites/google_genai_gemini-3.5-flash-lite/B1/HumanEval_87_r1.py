from solution import get_row

def test_example_1():
    lst = [
      [1, 2, 3, 4, 5, 6],
      [1, 2, 3, 4, 1, 6],
      [1, 2, 3, 4, 5, 1]
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_empty():
    assert get_row([], 1) == []

def test_example_jagged():
    lst = [[], [1], [1, 2, 3]]
    assert get_row(lst, 3) == [(2, 2)]

def test_no_match():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 5) == []

def test_all_empty_rows():
    lst = [[], [], []]
    assert get_row(lst, 1) == []

def test_multiple_matches_same_row_descending_columns():
    lst = [[5, 2, 5, 1, 5]]
    # Columns containing 5 are 0, 2, 4. Sorted descending by column: (0, 4), (0, 2), (0, 0)
    assert get_row(lst, 5) == [(0, 4), (0, 2), (0, 0)]

def test_multiple_rows_sorting():
    lst = [
        [7, 7],
        [1, 7],
        [7]
    ]
    # Row 0: (0, 1), (0, 0)
    # Row 1: (1, 1)
    # Row 2: (2, 0)
    # Result should be sorted by row ascending, and within row by column descending
    assert get_row(lst, 7) == [(0, 1), (0, 0), (1, 1), (2, 0)]
