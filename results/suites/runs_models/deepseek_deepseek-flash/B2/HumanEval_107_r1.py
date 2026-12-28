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


def test_22():
    # palindromes: 1..9 (4 even, 5 odd), 11, 22 -> even: 2 + 22 = 5, odd: 5 + 11 = 6
    assert even_odd_palindrome(22) == (5, 6)


def test_33():
    # palindromes: 1..9 (4 even, 5 odd), 11, 22, 33 -> even: 2,22 = 5, odd: 5+11+33 = 7
    assert even_odd_palindrome(33) == (5, 7)


def test_100():
    # palindromes up to 100: 1..9, 11,22,...,99
    # odd: 1,3,5,7,9 (5) + 11,33,55,77,99 (5) = 10
    # even: 2,4,6,8 (4) + 22,44,66,88 (4) = 8
    assert even_odd_palindrome(100) == (8, 10)


def test_101():
    # 101 is a palindrome and odd
    assert even_odd_palindrome(101) == (8, 11)


def test_111():
    # palindromes 101..111: 101, 111 -> both odd -> (8, 12)
    assert even_odd_palindrome(111) == (8, 12)


def test_999():
    # up to 999: 1..9 (9), 11..99 (9 palindromes: 5 odd, 4 even),
    # 101..999: aba; a in 1..9, b in 0..9 -> 90 palindromes,
    # even count: a even -> 4*10 = 40; odd: a odd -> 5*10 = 50
    # even total: 4 + 4 + 40 = 48 ; odd: 5 + 5 + 50 = 60
    assert even_odd_palindrome(999) == (48, 60)


def test_1000():
    assert even_odd_palindrome(1000) == (48, 60)


def test_type_and_length():
    result = even_odd_palindrome(100)
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_monotonic_non_decreasing():
    prev = (0, 0)
    for n in range(1, 60):
        cur = even_odd_palindrome(n)
        assert cur[0] >= prev[0]
        assert cur[1] >= prev[1]
        prev = cur
