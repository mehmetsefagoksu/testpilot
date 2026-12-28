from solution import *

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)

def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)

def test_n_equals_9():
    assert even_odd_palindrome(9) == (4, 5)

def test_n_equals_10():
    assert even_odd_palindrome(10) == (4, 5)

def test_n_equals_11():
    assert even_odd_palindrome(11) == (4, 6)

def test_large_n():
    res = even_odd_palindrome(100)
    assert isinstance(res, tuple)
    assert len(res) == 2
