import pytest
from solution import get_row

def test_example_1():
    lst = [
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

def test_example_2():
    assert get_row([], 1) == []

def test_example_3():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

def test_no_match():
    assert get_row([[1, 2], [3, 4]], 5) == []

def test_multiple_in_same_row():
    lst = [[5, 5, 5]]
    assert get_row(lst, 5) == [(0, 2), (0, 1), (0, 0)]

def test_empty_rows():
    lst = [[], [], []]
    assert get_row(lst, 1) == []
