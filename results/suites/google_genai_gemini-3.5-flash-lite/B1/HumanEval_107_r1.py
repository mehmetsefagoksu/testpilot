from solution import even_odd_palindrome

def test_example_1():
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    assert even_odd_palindrome(12) == (4, 6)

def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)

def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)

def test_n_values():
    assert even_odd_palindrome(4) == (2, 2)
    assert even_odd_palindrome(5) == (2, 3)
    assert even_odd_palindrome(6) == (3, 3)
    assert even_odd_palindrome(7) == (3, 4)
    assert even_odd_palindrome(8) == (4, 4)
    assert even_odd_palindrome(9) == (4, 5)
    assert even_odd_palindrome(10) == (4, 5)
    assert even_odd_palindrome(11) == (4, 6)

def test_return_type():
    res = even_odd_palindrome(10)
    assert isinstance(res, tuple)
    assert len(res) == 2
    assert isinstance(res[0], int)
    assert isinstance(res[1], int)
