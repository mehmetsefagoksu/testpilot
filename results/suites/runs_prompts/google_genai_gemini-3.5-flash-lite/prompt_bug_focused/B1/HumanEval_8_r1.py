from solution import sum_product

def test_empty_list():
    assert sum_product([]) == (0, 1)

def test_positive_numbers():
    assert sum_product([1, 2, 3, 4]) == (10, 24)

def test_single_element():
    assert sum_product([5]) == (5, 5)

def test_with_zeros():
    assert sum_product([0, 1, 2, 3]) == (6, 0)
    assert sum_product([0]) == (0, 0)

def test_negative_numbers():
    assert sum_product([-1, -2, -3]) == (-6, -6)
    assert sum_product([-1, 2, -3]) == (-2, 6)
