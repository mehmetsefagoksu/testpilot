from solution import sum_squares

def test_empty():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # i=0: 0%3==0 -> 1**2 = 1
    # i=1: 1%3!=0, 1%4!=0 -> 2
    # i=2: 2%3!=0, 2%4!=0 -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # i=0: 0%3==0 -> (-1)**2 = 1
    # i=1: 1 -> -5
    # i=2: 2 -> 2
    # i=3: 3%3==0 -> (-1)**2 = 1
    # i=4: 4%3 != 0 and 4%4 == 0 -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_multiple_of_3_and_4():
    # i=0: 0%3==0 -> 3**2 = 9
    # i=1: 10
    # i=2: 10
    # i=3: 3%3==0 -> 10**2 = 100
    # i=4: 4%3!=0 and 4%4==0 -> 10**3 = 1000
    # sum = 9 + 10 + 10 + 100 + 1000 = 1129
    assert sum_squares([3, 10, 10, 10, 10]) == 1129

def test_index_multiple_of_4_not_3():
    # i=0: 0%3==0 -> 2**2 = 4
    # i=1: 1
    # i=2: 1
    # i=3: 3%3==0 -> 1**2 = 1
    # i=4: 4%3!=0 and 4%4==0 -> 2**3 = 8
    assert sum_squares([2, 1, 1, 1, 2]) == 4 + 1 + 1 + 1 + 8

def test_other_indices():
    assert sum_squares([0, 5, 7]) == 0**2 + 5 + 7
