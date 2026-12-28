from solution import even_odd_palindrome

def test_even_odd_palindrome_example_1():
    # n = 3 -> Palindromes: 1, 2, 3 (Even: 2; Odd: 1, 3) -> (1, 2)
    assert even_odd_palindrome(3) == (1, 2)

def test_even_odd_palindrome_example_2():
    # n = 12 -> Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Evens: 2, 4, 6, 8 (4)
    # Odds: 1, 3, 5, 7, 9, 11 (6)
    # Output: (4, 6)
    assert even_odd_palindrome(12) == (4, 6)

def test_even_odd_palindrome_minimum_n():
    # n = 1 -> Palindromes: 1 (Even: 0, Odd: 1)
    assert even_odd_palindrome(1) == (0, 1)

def test_even_odd_palindrome_two():
    # n = 2 -> Palindromes: 1, 2 (Even: 2, Odd: 1) -> (1, 1)
    assert even_odd_palindrome(2) == (1, 1)

def test_even_odd_palindrome_with_double_digit_palindromes():
    # n = 20
    # Palindromes up to 20: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11 = 10 odds, 2 (2, 4, 6, 8) evens? Wait.
    # Let's check:
    # 1 to 9: 1, 2, 3, 4, 5, 6, 7, 8, 9 (Evens: 2,4,6,8 -> 4; Odds: 1,3,5,7,9 -> 5)
    # 10 to 20: 11 (Odd), no other two-digit palindrome since 22 > 20.
    # Total Evens: 4 (2, 4, 6, 8)
    # Total Odds: 6 (1, 3, 5, 7, 9, 11)
    assert even_odd_palindrome(20) == (4, 6)

def test_even_odd_palindrome_with_three_digit_palindromes():
    # n = 100
    # Palindromes up to 99:
    # 1-9: 9 palindromes (4 even: 2,4,6,8; 5 odd: 1,3,5,7,9)
    # 11, 22, 33, 44, 55, 66, 77, 88, 99 (9 palindromes, all odd)
    # Total for n=99: Evens = 4, Odds = 5 + 9 = 14.
    # For n=100: 100 is not a palindrome.
    assert even_odd_palindrome(100) == (4, 14)
