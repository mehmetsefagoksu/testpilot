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

def test_example_nested():
    lst = [[], [1], [1, 2, 3]]
    assert get_row(lst, 3) == [(2, 2)]

def test_no_matches():
    lst = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    assert get_row(lst, 7) == []

def test_all_empty_rows():
    lst = [[], [], []]
    assert get_row(lst, 1) == []

def test_single_element_matrix():
    lst = [[5]]
    assert get_row(lst, 5) == [(0, 0)]
    assert get_row(lst, 1) == []

def test_sorting_order_within_and_across_rows():
    # Row 0: multiple 1s -> should be sorted by column descending: (0, 3), (0, 1)
    # Row 1: single 1 -> (1, 0)
    # Row 2: multiple 1s -> should be sorted by column descending: (2, 4), (2, 2), (2, 0)
    # Rows should remain ordered by row ascending: 0, then 1, then 2.
    lst = [
        [0, 1, 0, 1],
        [1],
        [1, 0, 1, 0, 1]
    ]
    expected = [
        (0, 3), (0, 1),
        (1, 0),
        (2, 4), (2, 2), (2, 0)
    ]
    assert get_row(lst, 1) == expected

def test_negative_numbers_and_zeros():
    lst = [
        [0, -1, 0],
        [-1, 0, -1]
    ]
    assert get_row(lst, 0) == [(0, 2), (0, 0), (1, 1)]
    assert get_row(lst, -1) == [(0, 1), (1, 2), (1, 0)]
