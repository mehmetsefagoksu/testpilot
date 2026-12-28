import pytest
from solution import even_odd_palindrome


def test_even_odd_palindrome_example_1():
    # Input: 3 -> Palindromes: 1 (odd), 2 (even), 3 (odd)
    # Even count: 1 (2), Odd count: 2 (1, 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_even_odd_palindrome_example_2():
    # Input: 12 -> Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Even: 2, 4, 6, 8 (4 total)
    # Odd: 1, 3, 5, 7, 9, 11 (6 total)
    assert even_odd_palindrome(12) == (4, 6)


def test_even_odd_palindrome_single_digit():
    # Input: 1 -> Palindromes: 1
    # Even: 0, Odd: 1
    assert even_odd_palindrome(1) == (0, 1)


def test_even_odd_palindrome_up_to_two_digits():
    # Input: 20 -> Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Note: 22 is > 20, so 11 is the last one in range(1, 21).
    # Even: 2, 4, 6, 8 (4 total)
    # Odd: 1, 3, 5, 7, 9, 11 (6 total)
    assert even_odd_palindrome(20) == (4, 6)


def test_even_odd_palindrome_including_twenty_two():
    # Input: 22 -> Palindromes: 1..9, 11, 22
    # Even: 2, 4, 6, 8, 22 (5 total)
    # Odd: 1, 3, 5, 7, 9, 11 (6 total)
    assert even_odd_palindrome(22) == (5, 6)


def test_even_odd_palindrome_larger_range():
    # Test with n = 100
    # Palindromes up to 9: 9 (4 even: 2,4,6,8; 5 odd: 1,3,5,7,9)
    # 10-99 palindromes: 11, 22, 33, 44, 55, 66, 77, 88, 99
    # Even 10-99: 22, 44, 66, 88 (4 more) -> total even = 4 + 4 = 8
    # Odd 10-99: 11, 33, 55, 77, 99 (5 more) -> total odd = 5 + 5 = 10
    assert even_odd_palindrome(100) == (8, 10)
