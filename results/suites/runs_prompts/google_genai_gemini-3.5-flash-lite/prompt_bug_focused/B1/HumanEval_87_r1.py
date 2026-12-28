from solution import get_row

def test_examples():
    assert get_row([
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
    assert get_row([], 1) == []
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

def test_empty_list():
    assert get_row([], 5) == []

def test_empty_rows():
    assert get_row([[], [], []], 1) == []

def test_element_not_found():
    assert get_row([[1, 2], [3, 4]], 5) == []

def test_sorting_within_row_descending_and_row_ascending():
    lst = [
        [0, 2, 0, 2, 0, 2],
        [2, 0, 2, 0]
    ]
    assert get_row(lst, 2) == [(0, 5), (0, 3), (0, 1), (1, 2), (1, 0)]

def test_single_element_match():
    assert get_row([[7]], 7) == [(0, 0)]

def test_negative_numbers_and_zeros():
    lst = [
        [-1, 0, -1],
        [0, -1, 0]
    ]
    assert get_row(lst, -1) == [(0, 2), (0, 0), (1, 1)]
    assert get_row(lst, 0) == [(0, 1), (1, 2), (1, 0)]
