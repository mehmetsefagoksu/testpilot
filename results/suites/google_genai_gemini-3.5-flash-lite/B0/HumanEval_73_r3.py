from solution import smallest_change

def test_smallest_change_docstring_examples():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_smallest_change_empty_array():
    assert smallest_change([]) == 0

def test_smallest_change_single_element():
    assert smallest_change([5]) == 0

def test_smallest_change_even_length_palindrome():
    assert smallest_change([1, 2, 2, 1]) == 0

def test_smallest_change_even_length_needs_change():
    assert smallest_change([1, 2, 3, 4]) == 2

def test_smallest_change_negatives():
    assert smallest_change([-1, 2, 3, 1]) == 1
    assert smallest_change([-1, -2, -1]) == 0

def test_smallest_change_all_same():
    assert smallest_change([7, 7, 7, 7, 7]) == 0
