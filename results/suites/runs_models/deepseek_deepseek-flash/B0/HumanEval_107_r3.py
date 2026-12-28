from solution import *


def test_example_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_example_12():
    assert even_odd_palindrome(12) == (4, 6)


def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)


def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)


def test_n_equals_9():
    # 1..9: evens 2,4,6,8 (4), odds 1,3,5,7,9 (5)
    assert even_odd_palindrome(9) == (4, 5)


def test_n_equals_10():
    # 10 is not a palindrome, range 1..10 same palindromes as 1..9
    assert even_odd_palindrome(10) == (4, 5)


def test_n_equals_11():
    # 11 is an odd palindrome
    assert even_odd_palindrome(11) == (4, 6)


def test_n_equals_22():
    # 22 is an even palindrome; palindromes 1..9, 11, 22
    assert even_odd_palindrome(22) == (5, 6)


def test_n_equals_99():
    # 1..9 (4 even, 5 odd), 11,22,33,44,55,66,77,88,99
    # evens among these: 22,44,66,88 (+2,4,6,8) -> 8
    # odds: 1,3,5,7,9 + 11,33,55,77,99 -> 10
    assert even_odd_palindrome(99) == (8, 10)


def test_n_equals_100():
    # 100 not palindrome
    assert even_odd_palindrome(100) == (8, 10)


def test_n_equals_101():
    # 101 is an odd palindrome
    assert even_odd_palindrome(101) == (8, 11)


def test_n_equals_111():
    # 111 is an odd palindrome
    assert even_odd_palindrome(111) == (8, 12)


def test_n_equals_121():
    # 121 odd palindrome
    assert even_odd_palindrome(121) == (8, 13)


def test_n_equals_200():
    # palindromes 101,111,121,131,141,151,161,171,181,191
    # all odd (end with 1), plus previous 101..191 except 101 counted
    # odd: 1,3,5,7,9,11,33,55,77,99,101,111,121,131,141,151,161,171,181,191 -> 20
    # even: 2,4,6,8,22,44,66,88 -> 8
    assert even_odd_palindrome(200) == (8, 20)


def test_n_equals_202():
    # 202 is an even palindrome
    assert even_odd_palindrome(202) == (9, 20)


def test_n_equals_1000():
    # Count all palindromes 1..1000: 1..9 (9), 11..99 (9), 101..999 (90), plus 1000 no
    # total 108: 9+9+90 = 108
    # evens: 2,4,6,8 (4), 22,44,66,88 (4), and 3-digit palindromes aba where a in 1..9 (b 0..9)
    # 3-digit palindromes: 90 total; those ending in a even -> a in {2,4,6,8} -> 4*10 = 40
    # Wait: even palindrome aba with a even => 40; a odd => 50 odd
    # odd palindromes: 1,3,5,7,9 (5) + 11,33,55,77,99 (5) + 50 (3-digit with odd a) = 60
    # even palindromes: 4 + 4 + 40 = 48
    assert even_odd_palindrome(1000) == (48, 60)
