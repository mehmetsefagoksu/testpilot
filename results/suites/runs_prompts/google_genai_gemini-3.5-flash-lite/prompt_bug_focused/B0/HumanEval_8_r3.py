from solution import sum_product


def test_sum_product_empty_list():
    assert sum_product([]) == (0, 1)


def test_sum_product_single_element():
    assert sum_product([5]) == (5, 5)
    assert sum_product([0]) == (0, 0)
    assert sum_product([-3]) == (-3, -3)


def test_sum_product_multiple_positive_elements():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_sum_product_with_zero():
    assert sum_product([1, 2, 0, 4]) == (7, 0)
    assert sum_product([0, 0, 0]) == (0, 0)


def test_sum_product_with_negatives():
    # Sum: -1 + (-2) + (-3) = -6
    # Product: (-1) * (-2) * (-3) = -6
    assert sum_product([-1, -2, -3]) == (-6, -6)

    # Sum: -1 + 2 + (-3) = -2
    # Product: (-1) * 2 * (-3) = 6
    assert sum_product([-1, 2, -3]) == (-2, 6)
