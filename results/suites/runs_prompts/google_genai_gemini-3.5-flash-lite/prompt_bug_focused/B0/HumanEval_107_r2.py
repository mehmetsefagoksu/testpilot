from solution import even_odd_palindrome

def test_example_1():
    # Example 1 from docstring: n = 3
    # Palindromes in range(1, 4): 1, 2, 3 (1 even: 2; 2 odd: 1, 3)
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    # Example 2 from docstring: n = 12
    # Palindromes in range(1, 13): 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Evens: 2, 4, 6, 8 (4)
    # Odds: 1, 3, 5, 7, 9, 11 (6)
    assert even_odd_palindrome(12) == (4, 6)

def test_minimum_input():
    # n = 1 (inclusive range 1..1)
    # Palindrome: 1 (odd)
    assert even_odd_palindrome(1) == (0, 1)

def test_single_digit_even():
    # n = 2 (inclusive range 1..2)
    # Palindromes: 1 (odd), 2 (even)
    assert even_odd_palindrome(2) == (1, 1)

def test_range_crossing_double_digits():
    # n = 10
    # Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9
    # Evens: 2, 4, 6, 8 (4)
    # Odds: 1, 3, 5, 7, 9 (5)
    assert even_odd_palindrome(10) == (4, 5)

def test_double_digit_palindrome_boundary():
    # n = 11
    # Palindromes: 1..9 (4 evens, 5 odds) plus 11 (odd)
    # Total Evens: 4, Total Odds: 6
    assert even_odd_palindrome(11) == (4, 6)

def test_with_even_palindrome_in_double_digits():
    # n = 22
    # Palindromes up to 22:
    # 1-9: 1,2,3,4,5,6,7,8,9 (4 evens: 2,4,6,8; 5 odds: 1,3,5,7,9)
    # 11: odd
    # 22: even
    # Total Evens: 4 + 1 = 5
    # Total Odds: 5 + 1 = 6
    assert even_odd_palindrome(22) == (5, 6)

def test_upper_bound_range():
    # Test a larger number to ensure correctness across multiple decades
    # n = 100
    # Palindromes up to 100:
    # 1-9 (4 evens, 5 odds)
    # 11, 22, 33, 44, 55, 66, 77, 88, 99 (9 palindromes: 4 evens [22,44,66,88], 5 odds [11,33,55,77,99])
    # Total Evens = 4 + 4 = 8
    # Total Odds = 5 + 5 = 10
    assert even_odd_palindrome(100) == (8, 10)
