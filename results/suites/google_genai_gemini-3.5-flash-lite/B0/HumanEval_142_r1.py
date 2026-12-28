from solution import sum_squares

def test_sum_squares_empty():
    assert sum_squares([]) == 0

def test_sum_squares_example_1():
    # lst = [1, 2, 3]
    # i=0: index 0 (mult of 3) -> 1**2 = 1
    # i=1: index 1 (not mult of 3 or 4) -> 2
    # i=2: index 2 (not mult of 3 or 4) -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_sum_squares_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # i=0: index 0 (mult of 3) -> (-1)**2 = 1
    # i=1: index 1 -> -5
    # i=2: index 2 -> 2
    # i=3: index 3 (mult of 3) -> (-1)**2 = 1
    # i=4: index 4 (mult of 4 and not 3) -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_sum_squares_multiple_of_three_and_four():
    # Index 12 is a multiple of both 3 and 4.
    # The condition `i % 3 == 0` comes first, so it should be squared, not cubed.
    # Let's test an index 12 element: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5]
    # Length = 13. Indices 0 through 12.
    # i=0 (mult of 3): 0**2 = 0
    # i=3 (mult of 3): 0**2 = 0
    # i=4 (mult of 4, not 3): 0**3 = 0
    # i=6 (mult of 3): 0**2 = 0
    # i=8 (mult of 4, not 3): 0**3 = 0
    # i=9 (mult of 3): 0**2 = 0
    # i=12 (mult of 3 and 4): i % 3 == 0 triggers -> 5**2 = 25
    lst = [0] * 13
    lst[12] = 5
    assert sum_squares(lst) == 25

def test_sum_squares_multiple_of_four_not_three():
    # Index 4 is a multiple of 4 and not 3. Cube it.
    # lst = [0, 0, 0, 0, 2] -> i=4 -> 2**3 = 8
    assert sum_squares([0, 0, 0, 0, 2]) == 8

def test_sum_squares_unaffected_indices():
    # Indices 1, 2, 5, 7, 10, 11 are neither multiples of 3 nor 4.
    # lst = [0, 1, 2, 0, 0, 5]
    # i=0 (mult of 3): 0**2 = 0
    # i=1: 1
    # i=2: 2
    # i=3 (mult of 3): 0**2 = 0
    # i=4 (mult of 4): 0**3 = 0
    # i=5: 5
    # sum = 0 + 1 + 2 + 0 + 0 + 5 = 8
    assert sum_squares([0, 1, 2, 0, 0, 5]) == 8
