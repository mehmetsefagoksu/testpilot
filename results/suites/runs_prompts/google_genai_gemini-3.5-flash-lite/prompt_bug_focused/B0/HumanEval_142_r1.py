from solution import sum_squares

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # index 0: 0 % 3 == 0 -> 1**2 = 1
    # index 1: not multiple of 3 or 4 -> 2
    # index 2: not multiple of 3 or 4 -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # index 0: 0 % 3 == 0 -> (-1)**2 = 1
    # index 1: neither -> -5
    # index 2: neither -> 2
    # index 3: 3 % 3 == 0 -> (-1)**2 = 1
    # index 4: 4 % 4 == 0 and 4 % 3 != 0 -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_multiple_of_3():
    # Index 0: 0**2 = 0
    # Index 1: 5
    # Index 2: 5
    # Index 3: 2**2 = 4
    # Expected: 0 + 5 + 5 + 4 = 14
    assert sum_squares([0, 5, 5, 2]) == 14

def test_index_multiple_of_4_and_not_3():
    # Index 0: 0 % 3 == 0 -> 2**2 = 4
    # Index 1: 1
    # Index 2: 1
    # Index 3: 1
    # Index 4: 4 % 4 == 0 and 4 % 3 != 0 -> 2**3 = 8
    # Expected: 4 + 1 + 1 + 1 + 8 = 15
    assert sum_squares([2, 1, 1, 1, 2]) == 15

def test_index_multiple_of_both_3_and_4():
    # LCM of 3 and 4 is 12.
    # Index 0: 0 % 3 == 0 -> 2**2 = 4
    # Indices 1 to 11: unchanged
    # Index 12: 12 % 3 == 0 -> 2**2 = 4 (because `if i % 3 == 0` takes precedence over `elif i % 4 == 0`)
    lst = [2] + [1] * 11 + [2]
    # index 0 -> 4
    # indices 1..11 -> 1 * 11 = 11
    # index 12 -> 2**2 = 4 (since 12 % 3 == 0 matches the first `if`)
    # Total = 4 + 11 + 4 = 19
    assert sum_squares(lst) == 19

def test_single_element():
    assert sum_squares([5]) == 25  # index 0 -> 5**2 = 25

def test_all_branches_up_to_index_5():
    # i = 0: 0%3==0 -> lst[0]**2
    # i = 1: neither -> lst[1]
    # i = 2: neither -> lst[2]
    # i = 3: 3%3==0 -> lst[3]**2
    # i = 4: 4%4==0 and 4%3!=0 -> lst[4]**3
    # i = 5: neither -> lst[5]
    lst = [2, 2, 2, 2, 2, 2]
    # 2**2 + 2 + 2 + 2**2 + 2**3 + 2
    # = 4 + 2 + 2 + 4 + 8 + 2 = 22
    assert sum_squares(lst) == 22
