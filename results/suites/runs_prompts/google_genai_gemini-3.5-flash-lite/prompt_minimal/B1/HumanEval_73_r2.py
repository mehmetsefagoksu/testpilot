import pytest
from solution import smallest_change

def test_example_1():
    assert smallest_change([1,2,3,5,4,7,9,6]) == 4

def test_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1

def test_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_empty_and_single():
    assert smallest_change([]) == 0
    assert smallest_change([1]) == 0

def test_even_length_palindrome():
    assert smallest_change([1, 2, 2, 1]) == 0

def test_even_length_non_palindrome():
    assert smallest_change([1, 2, 3, 1]) == 1
