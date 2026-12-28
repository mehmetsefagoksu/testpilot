from solution import *

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # i=0: 0%3==0 -> 1**2 = 1
    # i=1: not mult of 3 or 4 -> 2
    # i=2: not mult of 3 or 4 -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # i=0: 0%3==0 -> (-1)**2 = 1
    # i=1: -> -5
    # i=2: -> 2
    # i=3: 3%3==0 -> (-1)**2 = 1
    # i=4: 4%4==0 and 4%3!=0 -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_multiple_of_3_and_4():
    # index 12 is a multiple of both 3 and 4.
    # Since `if i % 3 == 0` comes first, index 12 will be squared.
    lst = [1] * 13
    assert sum_squares(lst) == 13

def test_multiple_of_4_not_3():
    # i=0: 0%3 == 0 -> 2**2 = 4
    # i=1: 2
    # i=2: 2
    # i=3: 3%3 == 0 -> 2**2 = 4
    # i=4: 4%3 != 0 and 4%4 == 0 -> 2**3 = 8
    # sum = 4 + 2 + 2 + 4 + 8 = 20
    assert sum_squares([2, 2, 2, 2, 2]) == 20
