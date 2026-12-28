from solution import sum_product

def test_empty():
    assert sum_product([]) == (0, 1)

def test_sample():
    assert sum_product([1, 2, 3, 4]) == (10, 24)

def test_single_element():
    assert sum_product([5]) == (5, 5)

def test_negative_numbers():
    assert sum_product([-1, -2, -3]) == (-6, -6)

def test_zeros():
    assert sum_product([0, 5, 10]) == (15, 0)
