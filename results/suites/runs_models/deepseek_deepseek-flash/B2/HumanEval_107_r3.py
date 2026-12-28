from solution import *
import pytest


def test_example_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_example_12():
    assert even_odd_palindrome(12) == (4, 6)


def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)


def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)


def test_single_digits_n_equals_9():
    assert even_odd_palindrome(9) == (4, 5)


def test_n_equals_10():
    assert even_odd_palindrome(10) == (4, 5)


def test_n_equals_11():
    assert even_odd_palindrome(11) == (4, 6)


def test_n_equals_22():
    # palindromes <= 22: 1..9 (9), 11 (odd), 22 (even)
    # even: 2,4,6,8,22 -> 5 ; odd: 1,3,5,7,9,11 -> 6
    assert even_odd_palindrome(22) == (5, 6)


def test_n_equals_100():
    # palindromes in 1..100: 1-9 (9), 11,22,...,99 (9) -> total 18
    # even: 2,4,6,8 (4), 22,44,66,88 (4) -> 8
    # odd: 1,3,5,7,9 (5), 11,33,55,77,99 (5) -> 10
    assert even_odd_palindrome(100) == (8, 10)


def test_n_equals_1000():
    # single-digit palindromes: even 4 (2,4,6,8), odd 5 (1,3,5,7,9)
    # two-digit palindromes: even 4 (22,44,66,88), odd 5 (11,33,55,77,99)
    # three-digit palindromes: first digit even -> 4*10 = 40, odd -> 5*10 = 50
    # 1000 is not a palindrome
    assert even_odd_palindrome(1000) == (48, 60)


def test_n_equals_101():
    # 101 is an odd palindrome
    assert even_odd_palindrome(101) == (8, 11)


def test_n_equals_121():
    # 111, 121 are odd palindromes in 102..121
    assert even_odd_palindrome(121) == (8, 13)


def test_n_equals_200():
    # three-digit palindromes <= 200: 101,111,...,191 -> 10, all odd
    assert even_odd_palindrome(200) == (8, 20)


def test_returns_tuple():
    result = even_odd_palindrome(5)
    assert isinstance(result, tuple)
    assert result == (2, 3)


def test_n_equals_4():
    assert even_odd_palindrome(4) == (2, 2)


@pytest.mark.parametrize("n,expected", [
    (1, (0, 1)),
    (2, (1, 1)),
    (3, (1, 2)),
    (10, (4, 5)),
    (12, (4, 6)),
    (30, (5, 6)),
])
def test_parametrized(n, expected):
    assert even_odd_palindrome(n) == expected
