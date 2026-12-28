from solution import get_row

def test_example_1():
    matrix = [
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ]
    assert get_row(matrix, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_empty():
    assert get_row([], 1) == []

def test_example_ragged():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

def test_not_found():
    assert get_row([[1, 2], [3, 4]], 5) == []

def test_all_empty_rows():
    assert get_row([[], [], []], 1) == []

def test_multiple_in_same_row():
    assert get_row([[5, 1, 5, 2, 5]], 5) == [(0, 4), (0, 2), (0, 0)]

def test_row_sorting_and_column_sorting():
    matrix = [
        [9, 9],
        [8],
        [9, 1, 9]
    ]
    # row 0: (0, 1), (0, 0) -> sorted desc by col: [(0, 1), (0, 0)]
    # row 1: no 9
    # row 2: (2, 2), (2, 0) -> sorted desc by col: [(2, 2), (2, 0)]
    # overall sorted by row asc: [(0, 1), (0, 0), (2, 2), (2, 0)]
    assert get_row(matrix, 9) == [(0, 1), (0, 0), (2, 2), (2, 0)]
