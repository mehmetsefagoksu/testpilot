from solution import sum_squares

def test_sum_squares_empty():
    assert sum_squares([]) == 0

def test_sum_squares_example_1():
    # lst = [1, 2, 3]
    # Indices:
    # 0: multiple of 3 -> 1**2 = 1
    # 1: not multiple of 3 or 4 -> 2
    # 2: not multiple of 3 or 4 -> 3
    # Total: 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_sum_squares_example_3():
    # lst = [-1, -5, 2, -1, -5]
    # Indices:
    # 0: i=0 (mult of 3) -> (-1)**2 = 1
    # 1: i=1 (none) -> -5
    # 2: i=2 (none) -> 2
    # 3: i=3 (mult of 3) -> (-1)**2 = 1
    # 4: i=4 (mult of 4, not 3) -> (-5)**3 = -125
    # Total: 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_sum_squares_multiple_of_three_and_four():
    # Index 12 is a multiple of both 3 and 4.
    # The `if i % 3 == 0:` branch should trigger first.
    # Let's test an index 12 element: value 2 -> 2**2 = 4 (not 2**3 = 8)
    lst = [0] * 13
    lst[12] = 2
    # Indices:
    # 0: 0**2 = 0
    # 1..11: 0
    # 12: 12 % 3 == 0 -> 2**2 = 4
    assert sum_squares(lst) == 4

def test_sum_squares_pure_multiple_of_four():
    # Index 4 is a multiple of 4 and NOT a multiple of 3.
    # Value 3 -> 3**3 = 27
    lst = [0, 0, 0, 0, 3]
    # 0: 0
    # 1: 0
    # 2: 0
    # 3: 0**2 = 0
    # 4: 4 % 3 != 0 and 4 % 4 == 0 -> 3**3 = 27
    assert sum_squares(lst) == 27
