from solution import *

def test_docstring_examples():
    assert smallest_change([1,2,3,5,4,7,9,6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_empty():
    assert smallest_change([]) == 0

def test_single():
    assert smallest_change([5]) == 0

def test_two():
    assert smallest_change([1, 2]) == 1
    assert smallest_change([1, 1]) == 0

def test_odd():
    assert smallest_change([1, 1, 2]) == 1

def test_all_different_pairs():
    assert smallest_change([1, 2, 3, 4]) == 2

def test_negatives_and_zeros():
    assert smallest_change([0, -1, 0]) == 0
    assert smallest_change([-5, 0, 5]) == 1
    assert smallest_change([-1, -1, -1, -1]) == 0
