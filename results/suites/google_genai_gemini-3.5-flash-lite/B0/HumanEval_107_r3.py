from solution import even_odd_palindrome

def test_even_odd_palindrome_example_1():
    # n = 3 -> Palindromes: 1 (odd), 2 (even), 3 (odd)
    # Even count: 1 (2), Odd count: 2 (1, 3)
    assert even_odd_palindrome(3) == (1, 2)

def test_even_odd_palindrome_example_2():
    # n = 12 -> Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Even: 2, 4, 6, 8 (4 total)
    # Odd: 1, 3, 5, 7, 9, 11 (6 total)
    assert even_odd_palindrome(12) == (4, 6)

def test_even_odd_palindrome_minimum_n():
    # n = 1 -> Palindromes: 1
    # Even: 0, Odd: 1
    assert even_odd_palindrome(1) == (0, 1)

def test_even_odd_palindrome_two():
    # n = 2 -> Palindromes: 1, 2
    # Even: 1 (2), Odd: 1 (1)
    assert even_odd_palindrome(2) == (1, 1)

def test_even_odd_palindrome_ten():
    # n = 10 -> Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9
    # Even: 2, 4, 6, 8 (4 total)
    # Odd: 1, 3, 5, 7, 9 (5 total)
    assert even_odd_palindrome(10) == (4, 5)

def test_even_odd_palindrome_larger_bound():
    # Testing with a larger value up to the constraint 10^3
    # Just ensuring it runs correctly and returns a tuple of two ints
    result = even_odd_palindrome(100)
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], int)
    assert isinstance(result[1], int)
    # For n=100, known count is 9 even palindromes (2, 4, 6, 8, 22, 44, 66, 88) -> wait, let's verify 2-digit evens: 22, 44, 66, 88 (4) + single digits (4) = 8 even.
    # Odds: 1, 3, 5, 7, 9, 11, 33, 55, 77, 99 (10)
    assert result == (8, 10)
