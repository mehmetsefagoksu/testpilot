from solution import even_odd_palindrome

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)

def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)

def test_n_with_two_digit_palindromes():
    assert even_odd_palindrome(20) == (4, 6)

def test_return_type():
    res = even_odd_palindrome(10)
    assert isinstance(res, tuple)
    assert len(res) == 2
    assert all(isinstance(x, int) for x in res)
