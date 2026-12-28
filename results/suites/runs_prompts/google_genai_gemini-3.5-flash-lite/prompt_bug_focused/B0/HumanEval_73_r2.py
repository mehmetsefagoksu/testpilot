from solution import smallest_change

def test_empty_array():
    """Test an empty array."""
    assert smallest_change([]) == 0

def test_single_element():
    """Test an array with a single element (already a palindrome)."""
    assert smallest_change([5]) == 0

def test_two_elements_equal():
    """Test a two-element palindrome."""
    assert smallest_change([7, 7]) == 0

def test_two_elements_different():
    """Test a two-element non-palindrome requiring 1 change."""
    assert smallest_change([1, 2]) == 1

def test_odd_length_palindrome():
    """Test an odd-length array that is already a palindrome."""
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_even_length_palindrome():
    """Test an even-length array that is already a palindrome."""
    assert smallest_change([1, 2, 2, 1]) == 0

def test_docstring_examples():
    """Test the exact examples provided in the function docstring."""
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_all_elements_different():
    """Test an array where all elements are distinct."""
    assert smallest_change([1, 2, 3, 4, 5]) == 2

def test_negative_numbers():
    """Test arrays containing negative numbers."""
    assert smallest_change([-1, 2, -1]) == 0
    assert smallest_change([-1, 2, 3]) == 1
