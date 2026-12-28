from solution import sum_squares

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_multiple_of_four_not_three():
    assert sum_squares([1, 1, 1, 1, 2]) == 12

def test_neither_branch():
    assert sum_squares([0, 5]) == 5
