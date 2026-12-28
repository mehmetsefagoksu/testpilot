from solution import sum_squares

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # index 0: 0 % 3 == 0 -> 1**2 = 1
    # index 1: not mult of 3 or 4 -> 2
    # index 2: not mult of 3 or 4 -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_3_negative_numbers():
    # lst = [-1, -5, 2, -1, -5]
    # i=0: 0%3==0 -> (-1)**2 = 1
    # i=1: -> -5
    # i=2: -> 2
    # i=3: 3%3==0 -> (-1)**2 = 1
    # i=4: 4%4==0 and 4%3!=0 -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_multiple_of_3_only():
    # index 0: 0%3 == 0 -> 2**2 = 4
    # index 1: -> 10
    # index 2: -> 10
    # index 3: 3%3 == 0 -> 2**2 = 4
    # index 4: 4%4 == 0 and 4%3 != 0 -> 2**3 = 8
    # sum = 4 + 10 + 10 + 4 + 8 = 36
    assert sum_squares([2, 10, 10, 2, 2]) == 36

def test_index_multiple_of_4_not_3():
    # Test index 4 specifically:
    # i=0: 0**2 = 0
    # i=1: 1
    # i=2: 1
    # i=3: 3**2 = 9
    # i=4: 4%4==0 and 4%3!=0 -> 2**3 = 8
    # sum = 0 + 1 + 1 + 9 + 8 = 19
    assert sum_squares([0, 1, 1, 3, 2]) == 19

def test_index_multiple_of_both_3_and_4():
    # i=12 is a multiple of both 3 and 4 (12 % 3 == 0).
    # The `if i % 3 == 0:` branch comes first, so it squares instead of cubing.
    # Let's create a list of length 13 where index 12 has value 3.
    # indices: 0 to 12.
    # index 0: 0**2 = 0
    # indices 1-11: unchanged (all 0s in this test)
    # index 12: 12%3 == 0 -> 3**2 = 9
    lst = [0] * 13
    lst[12] = 3
    assert sum_squares(lst) == 9

def test_unaffected_indices():
    # Indices 1, 2, 5, 6, 7, 10, 11 should be unaffected
    # index 0 (mult of 3): 1**2 = 1
    # index 1 (neither): 2
    # index 2 (neither): 3
    # index 3 (mult of 3): 4**2 = 16
    # index 4 (mult of 4): 5**3 = 125
    lst = [1, 2, 3, 4, 5]
    # i=0: 1
    # i=1: 2
    # i=2: 3
    # i=3: 16 (4**2)
    # i=4: 125 (5**3)
    assert sum_squares(lst) == 1 + 2 + 3 + 16 + 125
