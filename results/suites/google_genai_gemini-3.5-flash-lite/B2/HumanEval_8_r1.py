from solution import sum_product

def test_sum_product_empty():
    assert sum_product([]) == (0, 1)

def test_sum_product_normal():
    assert sum_product([1, 2, 3, 4]) == (10, 24)

def test_sum_product_negatives_and_zeros():
    assert sum_product([0, 5, -3]) == (2, 0)
    assert sum_product([-1, -2, -3]) == (-6, -6)
