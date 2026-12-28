from solution import even_odd_palindrome

def test_even_odd_palindrome_example_1():
    # n = 3 -> palindromes: 1 (odd), 2 (even), 3 (odd)
    # evens: 1 (2), odds: 2 (1, 3)
    assert even_odd_palindrome(3) == (1, 2)

def test_even_odd_palindrome_example_2():
    # n = 12 -> palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # evens: 2, 4, 6, 8 (4 total)
    # odds: 1, 3, 5, 7, 9, 11 (6 total)
    assert even_odd_palindrome(12) == (4, 6)

def test_even_odd_palindrome_minimum():
    # n = 1 -> range(1, 2) -> 1 (odd)
    assert even_odd_palindrome(1) == (0, 1)

def test_even_odd_palindrome_includes_double_digit_even():
    # n = 22 -> palindromes up to 22:
    # 1-9 (odd: 1,3,5,7,9 [5]; even: 2,4,6,8 [4])
    # 11 (odd), 22 (even)
    # Total evens: 2, 4, 6, 8, 22 -> 5
    # Total odds: 1, 3, 5, 7, 9, 11 -> 6
    assert even_odd_palindrome(22) == (5, 6)

def test_even_odd_palindrome_max_bound_small():
    # Check a specific boundary like 10
    # Palindromes in 1..10: 1, 2, 3, 4, 5, 6, 7, 8, 9
    # Evens: 2, 4, 6, 8 (4)
    # Odds: 1, 3, 5, 7, 9 (5)
    assert even_odd_palindrome(10) == (4, 5)

def test_even_odd_palindrome_hundred():
    # n = 100
    # Palindromes up to 100 are 1-9 and 11, 22, 33, 44, 55, 66, 77, 88, 99
    # Evens: 2, 4, 6, 8, 22, 44, 66, 88 -> 8
    # Odds: 1, 3, 5, 7, 9, 11, 33, 55, 77, 99 -> 10
    assert even_odd_palindrome(100) == (8, 10)
