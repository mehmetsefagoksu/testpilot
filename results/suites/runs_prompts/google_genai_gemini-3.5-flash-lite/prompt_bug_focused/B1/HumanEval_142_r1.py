from solution import sum_squares

def test_empty():
    assert sum_squares([]) == 0

def test_example_1():
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_single_element():
    assert sum_squares([10]) == 100  # index 0 -> 10**2 = 100

def test_index_multiples_and_branches():
    # Index 0: i % 3 == 0 (and i % 4 == 0) -> squared: 2**2 = 4
    # Index 1: neither -> unchanged: 3
    # Index 2: neither -> unchanged: 4
    # Index 3: i % 3 == 0 -> squared: 5**2 = 25
    # Index 4: i % 4 == 0 and i % 3 != 0 -> cubed: 2**3 = 8
    # Index 5: neither -> unchanged: 1
    # Index 6: i % 3 == 0 -> squared: 3**2 = 9
    # Index 7: neither -> unchanged: 10
    # Index 8: i % 4 == 0 and i % 3 != 0 -> cubed: 2**3 = 8
    # Index 9: i % 3 == 0 -> squared: 4**2 = 16
    # Index 10: neither -> unchanged: 1
    # Index 11: neither -> unchanged: 1
    # Index 12: i % 3 == 0 (and i % 4 == 0) -> squared: 1**2 = 1
    
    lst = [2, 3, 4, 5, 2, 1, 3, 10, 2, 4, 1, 1, 1]
    # Expected:
    # 4 (idx 0)
    # + 3 (idx 1)
    # + 4 (idx 2)
    # + 25 (idx 3)
    # + 8 (idx 4)
    # + 1 (idx 5)
    # + 9 (idx 6)
    # + 10 (idx 7)
    # + 8 (idx 8)
    # + 16 (idx 9)
    # + 1 (idx 10)
    # + 1 (idx 11)
    # + 1 (idx 12)
    # Total = 4 + 3 + 4 + 25 + 8 + 1 + 9 + 10 + 8 + 16 + 1 + 1 + 1 = 91
    assert sum_squares(lst) == 91

def test_negative_numbers_and_zeros():
    # Index 0: 0**2 = 0
    # Index 1: -2
    # Index 2: 3
    # Index 3: (-4)**2 = 16
    # Index 4: (-2)**3 = -8
    lst = [0, -2, 3, -4, -2]
    # Sum: 0 + (-2) + 3 + 16 + (-8) = 9
    assert sum_squares(lst) == 9
