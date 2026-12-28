from solution import smallest_change

def test_examples_from_docstring():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_empty_array():
    # len(arr) // 2 is 0, loop doesn't run, ans = 0
    assert smallest_change([]) == 0

def test_single_element():
    # len(arr) // 2 is 0, loop doesn't run, ans = 0
    assert smallest_change([42]) == 0

def test_even_length_palindromic():
    assert smallest_change([1, 2, 2, 1]) == 0

def test_even_length_non_palindromic():
    assert smallest_change([1, 2, 3, 1]) == 1

def test_odd_length_palindromic():
    assert smallest_change([5, 4, 3, 4, 5]) == 0

def test_odd_length_multiple_changes():
    assert smallest_change([1, 9, 3, 8, 1]) == 2

def test_negative_numbers():
    assert smallest_change([-1, 2, -1]) == 0
    assert smallest_change([-1, 2, 3]) == 1

def test_mixed_elements_and_zeros():
    assert smallest_change([0, 0, 0]) == 0
    assert smallest_change([0, 1, 2]) == 1
