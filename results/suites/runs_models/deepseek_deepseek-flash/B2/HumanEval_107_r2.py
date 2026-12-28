from solution import *


def test_example_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_example_12():
    assert even_odd_palindrome(12) == (4, 6)


def test_one():
    assert even_odd_palindrome(1) == (0, 1)


def test_two():
    assert even_odd_palindrome(2) == (1, 1)


def test_nine():
    assert even_odd_palindrome(9) == (4, 5)


def test_ten():
    assert even_odd_palindrome(10) == (4, 5)


def test_eleven():
    assert even_odd_palindrome(11) == (4, 6)


def test_twenty_two():
    # palindromes <= 22: 1..9 (4 even: 2,4,6,8 / 5 odd), 11, 22
    assert even_odd_palindrome(22) == (5, 6)


def test_ninety_nine():
    assert even_odd_palindrome(99) == (8, 10)


def test_hundred():
    assert even_odd_palindrome(100) == (8, 10)


def test_111():
    # adds 101 and 111 to the <=100 counts (8, 10)
    assert even_odd_palindrome(111) == (8, 12)


def test_121():
    # adds 121 (odd) too
    assert even_odd_palindrome(121) == (8, 13)


def test_222():
    # odd 3-digit palindromes <= 222: 101..191 (10) plus 111? counted once -> total 10
    # even 3-digit palindromes <= 222: 202, 212, 222 -> 3
    assert even_odd_palindrome(222) == (8 + 3, 10 + 10)


def test_max_1000():
    assert even_odd_palindrome(1000) == (4 + 4 + 40, 5 + 5 + 50)


def test_zero():
    assert even_odd_palindrome(0) == (0, 0)
