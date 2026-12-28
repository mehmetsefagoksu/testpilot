from solution import get_row

def test_example_1():
    assert get_row([
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_2():
    assert get_row([], 1) == []

def test_example_3():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

def test_empty_list():
    assert get_row([], 5) == []

def test_empty_rows():
    assert get_row([[], [], []], 1) == []

def test_not_found():
    assert get_row([[1, 2], [3, 4]], 5) == []

def test_multiple_rows_sorting():
    lst = [
        [1, 2, 3],
        [2, 1, 2],
        [3, 3, 3],
        [4, 2, 5, 2]
    ]
    assert get_row(lst, 2) == [(0, 1), (1, 2), (1, 0), (3, 3), (3, 1)]
