from solution import even_odd_palindrome

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_single_digit():
    assert even_odd_palindrome(1) == (0, 1)

def test_larger_number_with_even_palindrome():
    # 22 is an even palindrome, 11 is odd, etc.
    res = even_odd_palindrome(22)
    # Palindromes up to 22:
    # 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22
    # Even: 2, 4, 6, 8, 22 -> 5
    # Odd: 1, 3, 5, 7, 9, 11 -> 6
    assert res == (5, 6)
