import pytest
from solution import even_odd_palindrome

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_n_1():
    assert even_odd_palindrome(1) == (0, 1)

def test_larger_n():
    assert even_odd_palindrome(22) == (5, 6)
