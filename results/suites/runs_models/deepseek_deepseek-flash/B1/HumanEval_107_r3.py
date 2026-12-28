from solution import *


def test_example_n3():
    assert even_odd_palindrome(3) == (1, 2)


def test_example_n12():
    assert even_odd_palindrome(12) == (4, 6)


def test_n1():
    assert even_odd_palindrome(1) == (0, 1)


def test_n2():
    assert even_odd_palindrome(2) == (1, 1)


def test_n9():
    assert even_odd_palindrome(9) == (4, 5)


def test_n10():
    assert even_odd_palindrome(10) == (4, 5)


def test_n11():
    assert even_odd_palindrome(11) == (4, 6)


def test_n22():
    assert even_odd_palindrome(22) == (5, 6)


def test_n100():
    assert even_odd_palindrome(100) == (8, 10)


def test_n101():
    assert even_odd_palindrome(101) == (8, 11)


def test_n_upper_bound():
    assert even_odd_palindrome(1000) == (48, 60)


def test_returns_tuple():
    result = even_odd_palindrome(12)
    assert isinstance(result, tuple)
    assert len(result) == 2
