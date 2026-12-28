from solution import even_odd_palindrome

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_single_digit():
    assert even_odd_palindrome(1) == (0, 1)

def test_with_even_palindrome():
    assert even_odd_palindrome(2) == (1, 1)
