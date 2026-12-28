from solution import sum_product


def test_sum_product_empty():
    assert sum_product([]) == (0, 1)


def test_sum_product_single_positive():
    assert sum_product([5]) == (5, 5)


def test_sum_product_single_negative():
    assert sum_product([-3]) == (-3, -3)


def test_sum_product_single_zero():
    assert sum_product([0]) == (0, 0)


def test_sum_product_multiple_positives():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_sum_product_with_zero():
    assert sum_product([1, 2, 0, 4]) == (7, 0)


def test_sum_product_with_negatives():
    assert sum_product([-1, 2, -3]) == (-2, 6)


def test_sum_product_all_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)
