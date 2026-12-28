from solution import get_row


def test_example_1():
    matrix = [
      [1, 2, 3, 4, 5, 6],
      [1, 2, 3, 4, 1, 6],
      [1, 2, 3, 4, 5, 1]
    ]
    assert get_row(matrix, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_example_empty():
    assert get_row([], 1) == []


def test_example_ragged():
    matrix = [[], [1], [1, 2, 3]]
    assert get_row(matrix, 3) == [(2, 2)]


def test_no_match():
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    assert get_row(matrix, 7) == []


def test_empty_rows():
    matrix = [[], [], []]
    assert get_row(matrix, 1) == []


def test_sorting_order_within_row_and_across_rows():
    # Row 0: two occurrences of 5 at cols 1 and 3 -> should sort descending by column: (0, 3), (0, 1)
    # Row 1: occurrence of 5 at col 2 -> (1, 2)
    # Row 2: two occurrences of 5 at cols 0 and 4 -> should sort descending by column: (2, 4), (2, 0)
    matrix = [
        [1, 5, 2, 5, 3],
        [1, 2, 5, 3],
        [5, 2, 3, 4, 5]
    ]
    expected = [
        (0, 3), (0, 1),
        (1, 2),
        (2, 4), (2, 0)
    ]
    assert get_row(matrix, 5) == expected


def test_single_element_matrix():
    assert get_row([[5]], 5) == [(0, 0)]
    assert get_row([[5]], 1) == []


def test_negative_numbers_and_zeros():
    matrix = [
        [0, -1, 0],
        [-1, 0, -1]
    ]
    # For x = 0:
    # Row 0: cols 2, 0 -> sorted desc by col: (0, 2), (0, 0)
    # Row 1: col 1 -> (1, 1)
    assert get_row(matrix, 0) == [(0, 2), (0, 0), (1, 1)]

    # For x = -1:
    # Row 0: col 1 -> (0, 1)
    # Row 1: cols 2, 0 -> sorted desc by col: (1, 2), (1, 0)
    assert get_row(matrix, -1) == [(0, 1), (1, 2), (1, 0)]
