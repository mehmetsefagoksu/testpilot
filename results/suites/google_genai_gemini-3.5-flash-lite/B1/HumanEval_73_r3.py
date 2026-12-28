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
    assert smallest_change([1, 2, 3, 4]) == 2

def test_odd_length():
    assert smallest_change([1, 2, 1]) == 0
    assert smallest_change([1, 2, 3]) == 1

def test_negatives_and_duplicates():
    assert smallest_change([-1, 2, -1]) == 0
    assert smallest_change([-1, -2, 1]) == 1
