from solution import get_row


def test_example_1():
    lst = [
      [1, 2, 3, 4, 5, 6],
      [1, 2, 3, 4, 1, 6],
      [1, 2, 3, 4, 5, 1]
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_example_empty_list():
    assert get_row([], 1) == []


def test_example_jagged_list():
    lst = [[], [1], [1, 2, 3]]
    assert get_row(lst, 3) == [(2, 2)]


def test_element_not_found():
    lst = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    assert get_row(lst, 10) == []


def test_empty_inner_lists():
    lst = [[], [], []]
    assert get_row(lst, 1) == []


def test_multiple_elements_same_row_descending_columns():
    # Row 0 has multiple 5s at columns 1, 3, and 5.
    # Should be sorted by row ascending (0), then by column descending (5, 3, 1).
    lst = [
        [2, 5, 1, 5, 0, 5]
    ]
    assert get_row(lst, 5) == [(0, 5), (0, 3), (0, 1)]


def test_sorting_by_row_then_column_descending():
    lst = [
        [7, 7],         # (0, 1), (0, 0) -> sorted: (0, 1), (0, 0)
        [],             # no matches
        [7, 2, 7, 7]    # (2, 3), (2, 2), (2, 0) -> sorted: (2, 3), (2, 2), (2, 0)
    ]
    expected = [(0, 1), (0, 0), (2, 3), (2, 2), (2, 0)]
    assert get_row(lst, 7) == expected


def test_negative_numbers_and_zeros():
    lst = [
        [0, -1, 0],
        [-1, -1, 5]
    ]
    # Searching for -1:
    # Row 0: col 1
    # Row 1: col 1, col 0
    # Expected: row 0 sorted (0, 1), row 1 sorted by col desc (1, 1), (1, 0)
    assert get_row(lst, -1) == [(0, 1), (1, 1), (1, 0)]
