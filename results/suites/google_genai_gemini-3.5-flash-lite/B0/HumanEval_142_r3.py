from solution import sum_squares

def test_sum_squares_empty():
    assert sum_squares([]) == 0

def test_sum_squares_example_1():
    # lst = [1, 2, 3]
    # i=0: 0%3==0 -> 1**2 = 1
    # i=1: neither -> 2
    # i=2: neither -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_sum_squares_example_2():
    assert sum_squares([]) == 0

def test_sum_squares_example_3():
    # lst = [-1, -5, 2, -1, -5]
    # i=0: 0%3==0 -> (-1)**2 = 1
    # i=1: neither -> -5
    # i=2: neither -> 2
    # i=3: 3%3==0 -> (-1)**2 = 1
    # i=4: 4%4==0 and 4%3!=0 -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_sum_squares_multiple_of_three_and_four():
    # i=12: 12%3 == 0 (matches first condition: square)
    # lst = [0] * 13, where lst[12] = 2
    lst = [0] * 12 + [2]
    # i=12 is a multiple of 3 (12 % 3 == 0), so it should be squared: 2**2 = 4
    assert sum_squares(lst) == 4

def test_sum_squares_multiple_of_four_only():
    # i=4: 4%3 != 0 and 4%4 == 0 (cubed)
    # lst length 5: indices 0, 1, 2, 3, 4
    # lst = [1, 1, 1, 1, 2]
    # i=0: 0%3==0 -> 1**2 = 1
    # i=1: 1
    # i=2: 2
    # i=3: 3%3==0 -> 1**2 = 1
    # i=4: 4%3!=0 and 4%4==0 -> 2**3 = 8
    # sum = 1 + 1 + 1 + 1 + 8 = 12
    assert sum_squares([1, 1, 1, 1, 2]) == 12
