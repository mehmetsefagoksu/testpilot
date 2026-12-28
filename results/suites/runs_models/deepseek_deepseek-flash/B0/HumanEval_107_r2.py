import pytest
from solution import *


def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)


def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)


def test_n_equals_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_n_equals_9():
    assert even_odd_palindrome(9) == (4, 5)


def test_n_equals_10():
    assert even_odd_palindrome(10) == (4, 5)


def test_n_equals_11():
    assert even_odd_palindrome(11) == (4, 6)


def test_n_equals_12():
    assert even_odd_palindrome(12) == (4, 6)


def test_n_equals_22():
    # even palindromes: 2,4,6,8,22 -> 5; odd: 1,3,5,7,9,11 -> 6
    assert even_odd_palindrome(22) == (5, 6)


def test_n_equals_21():
    assert even_odd_palindrome(21) == (4, 6)


def test_n_equals_100():
    # even: 2,4,6,8,22,44,66,88 -> 8
    # odd: 1,3,5,7,9,11,33,55,77,99 -> 10
    assert even_odd_palindrome(100) == (8, 10)


def test_n_equals_99():
    assert even_odd_palindrome(99) == (8, 10)


def test_n_equals_101():
    assert even_odd_palindrome(101) == (8, 11)


def test_n_equals_121():
    # up to 101 adds 101 (odd); 111 (odd), 121 (odd)
    # even: 2,4,6,8,22,44,66,88 -> 8
    # odd: 1,3,5,7,9,11,33,55,77,99,101,111,121 -> 13
    assert even_odd_palindrome(121) == (8, 13)


def test_n_equals_111():
    assert even_odd_palindrome(111) == (8, 12)


def test_n_equals_1000():
    # even palindromes 1..1000:
    # single digit: 2,4,6,8 (4)
    # two digit: 22,44,66,88 (4)
    # three digit: aba with a even, b any -> a in {2,4,6,8} (4) * 10 = 40
    # total even = 48
    # odd palindromes 1..1000:
    # single digit: 1,3,5,7,9 (5)
    # two digit: 11,33,55,77,99 (5)
    # three digit: a in {1,3,5,7,9} (5) * 10 = 50
    # total odd = 60
    assert even_odd_palindrome(1000) == (48, 60)


def test_n_equals_999():
    assert even_odd_palindrome(999) == (48, 60)


def test_n_equals_200():
    # evens: 4 single, 4 two-digit, 3-digit with a=2 and b 0..9, but 202 <= 200? no
    # 3-digit even palindromes <= 200: none except 202>200, so only aba with a=... none
    # wait 2?ba starts at 202, so 0
    # evens = 8
    # odds <= 200: 5 single + 5 two-digit + three digit odd with a=1: 101,111,121,131,141,151,161,171,181,191 (10)
    # total odd = 20
    assert even_odd_palindrome(200) == (8, 20)


def test_n_equals_202():
    assert even_odd_palindrome(202) == (9, 20)


def test_return_type_is_tuple():
    result = even_odd_palindrome(12)
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_counts_are_integers():
    even_count, odd_count = even_odd_palindrome(50)
    assert isinstance(even_count, int)
    assert isinstance(odd_count, int)


def test_monotonic_properties():
    # Total counts should never decrease as n grows
    prev = even_odd_palindrome(1)
    for n in range(2, 200):
        cur = even_odd_palindrome(n)
        assert cur[0] >= prev[0]
        assert cur[1] >= prev[1]
        prev = cur
