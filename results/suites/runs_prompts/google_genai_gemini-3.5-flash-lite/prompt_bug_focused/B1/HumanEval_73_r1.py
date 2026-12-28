from solution import smallest_change

def test_examples():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_empty_and_single():
    assert smallest_change([]) == 0
    assert smallest_change([5]) == 0

def test_even_length():
    assert smallest_change([1, 2, 2, 1]) == 0
    assert smallest_change([1, 2, 3, 1]) == 1

def test_odd_length():
    assert smallest_change([1, 2, 3, 2, 1]) == 0
    assert smallest_change([1, 2, 3, 4, 1]) == 1

def test_multiple_changes_needed():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3
    assert smallest_change([9, 8, 7, 1, 2, 3]) == 3

def test_negative_numbers_and_zeros():
    assert smallest_change([-1, -2, -2, -1]) == 0
    assert smallest_change([0, 0, 0, 0]) == 0
    assert smallest_change([-1, 2, 3, -1]) == 1
