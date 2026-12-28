from solution import sum_product

def test_sum_product_empty():
    assert sum_product([]) == (0, 1)

def test_sum_product_normal():
    assert sum_product([1, 2, 3, 4]) == (10, 24)

def test_sum_product_single_element():
    assert sum_product([5]) == (5, 5)

def test_sum_product_negatives_and_zeros():
    assert sum_product([0, 5, -2]) == (3, 0)
