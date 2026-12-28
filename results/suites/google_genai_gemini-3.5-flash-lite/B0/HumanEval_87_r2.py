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


def test_example_jagged_with_empty():
    lst = [[], [1], [1, 2, 3]]
    assert get_row(lst, 3) == [(2, 2)]


def test_not_found():
    lst = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    assert get_row(lst, 7) == []


def test_multiple_in_same_row():
    # Within the same row, columns should be sorted in descending order.
    lst = [
        [5, 5, 5, 5]
    ]
    # Indices are 0, 1, 2, 3. Descending order by column: (0, 3), (0, 2), (0, 1), (0, 0)
    assert get_row(lst, 5) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_sorting_rows_ascending_cols_descending():
    lst = [
        [9, 1, 9],
        [],
        [9, 9],
        [1, 9]
    ]
    # Row 0: 9 at col 0, 2 -> sorted descending by col: (0, 2), (0, 0)
    # Row 1: none
    # Row 2: 9 at col 0, 1 -> sorted descending by col: (2, 1), (2, 0)
    # Row 3: 9 at col 1 -> sorted descending by col: (3, 1)
    # Rows combined in ascending order: (0, 2), (0, 0), (2, 1), (2, 0), (3, 1)
    assert get_row(lst, 9) == [(0, 2), (0, 0), (2, 1), (2, 0), (3, 1)]


def test_all_empty_rows():
    lst = [[], [], []]
    assert get_row(lst, 1) == []


def test_negative_numbers_and_zeros():
    lst = [
        [0, -1, 0],
        [-1, 0, -1]
    ]
    # For 0:
    # Row 0: cols 0, 2 -> (0, 2), (0, 0)
    # Row 1: col 1 -> (1, 1)
    assert get_row(lst, 0) == [(0, 2), (0, 0), (1, 1)]
    # For -1:
    # Row 0: col 1 -> (0, 1)
    # Row 1: cols 0, 2 -> (1, 2), (1, 0)
    assert get_row(lst, -1) == [(0, 1), (1, 2), (1, 0)]
