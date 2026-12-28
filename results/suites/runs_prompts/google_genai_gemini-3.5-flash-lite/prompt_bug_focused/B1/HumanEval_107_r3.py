from solution import *

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_min_n():
    assert even_odd_palindrome(1) == (0, 1)

def test_two():
    assert even_odd_palindrome(2) == (1, 1)

def test_nine():
    assert even_odd_palindrome(9) == (4, 5)

def test_ten():
    assert even_odd_palindrome(10) == (4, 5)

def test_eleven():
    assert even_odd_palindrome(11) == (4, 6)

def test_large_n():
    # Palindromes up to 22:
    # 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22
    # Odd palindromes <= 22: 1, 3, 5, 7, 9, 11 (6 odd)
    # Even palindromes <= 22: 2, 4, 6, 8, 22 (5 even)
    assert even_odd_palindrome(22) == (5, 6)
