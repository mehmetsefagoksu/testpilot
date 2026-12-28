from solution import sum_squares

def test_examples():
    assert sum_squares([1, 2, 3]) == 6
    assert sum_squares([]) == 0
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_additional_branches():
    # Index 0: 0 % 3 == 0 (squared) -> 10^2 = 100
    # Index 1: 1 % 3 != 0, 1 % 4 != 0 (unchanged) -> 2
    # Index 2: 2 % 3 != 0, 2 % 4 != 0 (unchanged) -> 3
    # Index 3: 3 % 3 == 0 (squared) -> 4^2 = 16
    # Index 4: 4 % 3 != 0 and 4 % 4 == 0 (cubed) -> 5^3 = 125
    # Sum: 100 + 2 + 3 + 16 + 125 = 246
    assert sum_squares([10, 2, 3, 4, 5]) == 246
