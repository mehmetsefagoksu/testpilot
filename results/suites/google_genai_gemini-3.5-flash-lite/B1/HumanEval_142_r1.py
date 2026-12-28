from solution import sum_squares

def test_examples():
    assert sum_squares([1, 2, 3]) == 6
    assert sum_squares([]) == 0
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_multiple_of_3():
    assert sum_squares([3, 4, 5]) == 18

def test_index_multiple_of_4_and_not_3():
    # i=0: 0%3==0 -> 2**2 = 4
    # i=1: neither -> 3
    # i=2: neither -> 4
    # i=3: 3%3==0 -> 5**2 = 25
    # i=4: 4%3!=0 and 4%4==0 -> 2**3 = 8
    # sum = 4 + 3 + 4 + 25 + 8 = 44
    assert sum_squares([2, 3, 4, 5, 2]) == 44

def test_index_multiple_of_12():
    lst = [1] * 13
    lst[12] = 3
    assert sum_squares(lst) == 12 * 1 + 9
