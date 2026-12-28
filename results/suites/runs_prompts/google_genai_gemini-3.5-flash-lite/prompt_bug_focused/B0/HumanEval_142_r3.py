from solution import *

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # i=0: 0%3==0 -> 1**2 = 1
    # i=1: 1%3!=0, 1%4!=0 -> 2
    # i=2: 2%3!=0, 2%4!=0 -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    assert sum_squares([]) == 0

def test_example_3():
    # lst = [-1, -5, 2, -1, -5]
    # i=0: 0%3==0 -> (-1)**2 = 1
    # i=1: unchanged -> -5
    # i=2: unchanged -> 2
    # i=3: 3%3==0 -> (-1)**2 = 1
    # i=4: 4%3!=0 and 4%4==0 -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_multiple_of_3_takes_precedence_over_4():
    # Index 12 is a multiple of both 3 and 4.
    # The `if i % 3 == 0:` branch should execute first (squaring, not cubing).
    # Let's test a list long enough to hit index 12.
    # Value at index 12 = 3. Squared = 9. If cubed (wrongly), it would be 27.
    lst = [1] * 13
    lst[12] = 3
    # Indices:
    # 0: 0%3==0 -> 1**2 = 1
    # 1, 2, 4, 5, 7, 8, 10, 11: unchanged (each 1) -> 8 ones
    # 3, 6, 9: 3%3==0 -> 1**2 = 1 (three ones)
    # 12: 12%3==0 -> 3**2 = 9
    # Total sum should be: (sum of 0 to 11 except index 12 if they were 1) + 9
    # Let's verify with a simpler explicit list:
    # index 0: 0%3==0 -> 2**2 = 4
    # index 1: unchanged -> 1
    # index 2: unchanged -> 1
    # index 3: 3%3==0 -> 1**2 = 1
    # index 4: 4%3!=0 and 4%4==0 -> 2**3 = 8
    # index 5: unchanged -> 1
    # index 6: 6%3==0 -> 1**2 = 1
    # index 7: unchanged -> 1
    # index 8: 8%3!=0 and 8%4==0 -> 1**3 = 1
    # index 9: 9%3==0 -> 1**2 = 1
    # index 10: unchanged -> 1
    # index 11: unchanged -> 1
    # index 12: 12%3==0 -> 2**2 = 4 (Since index 12 is a multiple of 3, it squares, not cubes)
    # Let's test a specific smaller index overlap if any (LCM of 3 and 4 is 12).
    # Index 12 is the first index where both apply.
    
    sub_lst = [2, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2]
    # i=0: 0%3==0 -> 2**2 = 4
    # i=1: 1
    # i=2: 1
    # i=3: 3%3==0 -> 1**2 = 1
    # i=4: 4%3!=0, 4%4==0 -> 2**3 = 8
    # i=5: 1
    # i=6: 6%3==0 -> 1**2 = 1
    # i=7: 1
    # i=8: 8%4==0, 8%3!=0 -> 1**3 = 1
    # i=9: 9%3==0 -> 1**2 = 1
    # i=10: 1
    # i=11: 1
    # i=12: 12%3==0 -> 2**2 = 4 (squares because i%3 == 0 checked first)
    expected = 4 + 1 + 1 + 1 + 8 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 4
    assert sum_squares(sub_lst) == expected

def test_index_multiple_of_4_only():
    # Index 4: 4%3 != 0, 4%4 == 0 -> cubes
    # lst of length 5: indices 0, 1, 2, 3, 4
    lst = [1, 1, 1, 1, 2]
    # i=0: 0%3==0 -> 1**2 = 1
    # i=1: 1
    # i=2: 2
    # i=3: 3%3==0 -> 1**2 = 1
    # i=4: 4%3!=0 and 4%4==0 -> 2**3 = 8
    # sum = 1 + 1 + 1 + 1 + 8 = 12
    assert sum_squares([1, 1, 1, 1, 2]) == 12

def test_index_neither_multiple_of_3_nor_4():
    # Indices 1, 2, 5
    lst = [10, 20, 30, 40, 50, 60]
    # i=0: 0%3==0 -> 10**2 = 100
    # i=1: 20
    # i=2: 30
    # i=3: 3%3==0 -> 40**2 = 1600
    # i=4: 4%3!=0 and 4%4==0 -> 50**3 = 125000
    # i=5: 60
    expected = (10**2) + 20 + 30 + (40**2) + (50**3) + 60
    assert sum_squares(lst) == expected

def test_single_element():
    assert sum_squares([5]) == 25  # index 0 -> 5**2
    assert sum_squares([0]) == 0
