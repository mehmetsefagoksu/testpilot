from solution import sum_squares

def test_examples():
    assert sum_squares([1, 2, 3]) == 6
    assert sum_squares([]) == 0
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_multiple_of_three():
    # Index 0: 0 % 3 == 0 -> 2**2 = 4
    # Index 1: 1 % 3 != 0, 1 % 4 != 0 -> 3
    # Index 2: 2 % 3 != 0, 2 % 4 != 0 -> 4
    # Index 3: 3 % 3 == 0 -> 5**2 = 25
    # lst = [2, 3, 4, 5] -> squares at 0, 3 -> [4, 3, 4, 25] -> sum = 36
    assert sum_squares([2, 3, 4, 5]) == 36

def test_multiple_of_four_not_three():
    # Index 0: 0 % 3 == 0 -> 2**2 = 4
    # Index 1: 1 -> 3
    # Index 2: 2 -> 4
    # Index 3: 3 % 3 == 0 -> 5**2 = 25
    # Index 4: 4 % 3 != 0 and 4 % 4 == 0 -> (-2)**3 = -8
    # lst = [2, 3, 4, 5, -2] -> indices: 0(sq), 1, 2, 3(sq), 4(cube)
    # [4, 3, 4, 25, -8] -> sum = 28
    assert sum_squares([2, 3, 4, 5, -2]) == 28

def test_index_divisible_by_both_three_and_four():
    # Index 0 is divisible by 3 and 4 (0 % 3 == 0, 0 % 4 == 0).
    # The `if i % 3 == 0:` branch takes precedence.
    # For lst = [3], index 0 -> 3**2 = 9
    assert sum_squares([3]) == 9
