from solution import even_odd_palindrome

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_single_digit():
    assert even_odd_palindrome(1) == (0, 1)

def test_up_to_10():
    assert even_odd_palindrome(10) == (4, 5)

def test_up_to_11():
    assert even_odd_palindrome(11) == (4, 6)
