from solution import sum_product


def test_empty_list():
    """Test empty list returns (0, 1) as specified in docstring."""
    assert sum_product([]) == (0, 1)


def test_single_element_positive():
    """Test list with a single positive integer."""
    assert sum_product([5]) == (5, 5)


def test_single_element_zero():
    """Test list with a single zero."""
    assert sum_product([0]) == (0, 0)


def test_single_element_negative():
    """Test list with a single negative integer."""
    assert sum_product([-3]) == (-3, -3)


def test_multiple_elements_positive():
    """Test standard case with multiple positive integers."""
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_multiple_elements_with_zero():
    """Test that including zero correctly zeroes out the product while sum continues."""
    assert sum_product([1, 2, 0, 4]) == (7, 0)


def test_multiple_elements_with_negatives():
    """Test combinations of positive and negative numbers."""
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_multiple_elements_negative_product():
    """Test a list resulting in a negative product and negative sum."""
    assert sum_product([-1, -2, -3]) == (-6, -6)
