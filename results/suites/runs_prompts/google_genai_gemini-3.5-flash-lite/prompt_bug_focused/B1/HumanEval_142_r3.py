from solution import sum_squares

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # indices: 0 (mult of 3 -> 1^2 = 1), 1 (not mult of 3 or 4 -> 2), 2 (not mult of 3 or 4 -> 3)
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1,-5,2,-1,-5]
    # index 0: 0 % 3 == 0 -> (-1)**2 = 1
    # index 1: neither -> -5
    # index 2: neither -> 2
    # index 3: 3 % 3 == 0 -> (-1)**2 = 1
    # index 4: 4 % 4 == 0 and 4 % 3 != 0 -> (-5)**3 = -125
    # total = 1 - 5 + 2 + 1 - 125 = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_single_element():
    assert sum_squares([5]) == 25  # index 0, mult of 3 -> 5^2 = 25

def test_index_three_is_multiple_of_three():
    # index 3 is a multiple of 3, so it squares (not cubes, because it hits first `if i % 3 == 0`)
    # lst = [0, 0, 0, 3] -> indices 0, 1, 2, 3
    # index 0: 0^2 = 0
    # index 1: 0
    # index 2: 0
    # index 3: 3^2 = 9
    assert sum_squares([0, 0, 0, 3]) == 9

def test_index_four_is_multiple_of_four_not_three():
    # lst length 5: indices 0 to 4
    # index 0: 1^2 = 1
    # index 1: 1
    # index 2: 1
    # index 3: 1^2 = 1
    # index 4: mult of 4 and not 3 -> 2^3 = 8
    # sum = 1 + 1 + 1 + 1 + 8 = 12
    assert sum_squares([1, 1, 1, 1, 2]) == 12

def test_index_twelve_both_3_and_4():
    # index 12 is a multiple of both 3 and 4. Should be squared according to first condition (`i % 3 == 0`).
    lst = [1] * 13
    lst[12] = 5
    # index 12 -> 5^2 = 25
    # indices 0-11: 1s (some squared, some cubed, some unchanged)
    # let's verify exact sum or use a simpler structure where others don't matter or are 0:
    # Actually, if we put 0 everywhere else:
    lst = [0] * 13
    lst[12] = 5
    # index 0: 0^2 = 0
    # ...
    # index 12: 5^2 = 25 (since 12 % 3 == 0)
    assert sum_squares(lst) == 25

def test_negative_numbers_and_various_indices():
    # Indices up to 6
    # 0: 3*0 -> 2**2 = 4
    # 1: 3 -> 3
    # 2: 4 -> 4
    # 3: 3*1 -> (-2)**2 = 4
    # 4: 4*1 and not 3 -> (-3)**3 = -27
    # 5: 5 -> 5
    # 6: 3*2 -> 1**2 = 1
    lst = [2, 3, 4, -2, -3, 5, 1]
    # Expected:
    # i=0: 2**2 = 4
    # i=1: 3
    # i=2: 4
    # i=3: (-2)**2 = 4
    # i=4: (-3)**3 = -27
    # i=5: 5
    # i=6: 1**2 = 1
    # sum = 4 + 3 + 4 + 4 - 27 + 5 + 1 = -6
    assert sum_squares(lst) == -6
