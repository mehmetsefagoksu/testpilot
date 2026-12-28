import pytest
from solution import even_odd_palindrome

def test_even_odd_palindrome_example_1():
    # Input: 3
    # Palindromes: 1 (odd), 2 (even), 3 (odd) -> even: 1, odd: 2
    assert even_odd_palindrome(3) == (1, 2)

def test_even_odd_palindrome_example_2():
    # Input: 12
    # Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Even palindromes: 2, 4, 6, 8 (4)
    # Odd palindromes: 1, 3, 5, 7, 9, 11 (6)
    assert even_odd_palindrome(12) == (4, 6)

def test_even_odd_palindrome_n_equals_1():
    # Input: 1
    # Palindromes: 1 (odd)
    assert even_odd_palindrome(1) == (0, 1)

def test_even_odd_palindrome_n_equals_2():
    # Input: 2
    # Palindromes: 1 (odd), 2 (even)
    assert even_odd_palindrome(2) == (1, 1)

def test_even_odd_palindrome_n_includes_two_digit_palindromes():
    # Input: 20
    # Palindromes up to 20: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22 (22 is out of range)
    # Range is 1 to 20 inclusive. Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Even: 2, 4, 6, 8 -> 4
    # Odd: 1, 3, 5, 7, 9, 11 -> 6
    assert even_odd_palindrome(20) == (4, 6)

def test_even_odd_palindrome_n_with_larger_even_palindrome():
    # Input: 22
    # Palindromes up to 22: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22
    # Even: 2, 4, 6, 8, 22 -> 5
    # Odd: 1, 3, 5, 7, 9, 11 -> 6
    assert even_odd_palindrome(22) == (5, 6)
