from solution import sum_product


def test_empty():
    assert sum_product([]) == (0, 1)


def test_sample():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_single_element():
    assert sum_product([5] == (5, 5)) if False else sum_product([5]) == (5, 5)
    assert sum_product([0]) == (0, 0)


def test_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)
    assert sum_product([-1]) == (-1, -1)


def test_zeros():
    assert sum_product([0, 5, 10]) == (15, 0)
    assert sum_product([0]) == (0, 0)
    assert sum_product([0, 0, 0]) == (0, 0)


def test_mixed_signs():
    assert sum_product([2, -3, 4]) == (3, -24)
