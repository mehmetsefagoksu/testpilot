from solution import *


def test_example_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_example_12():
    assert even_odd_palindrome(12) == (4, 6)


def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)


def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)


def test_single_digit_range():
    # 1..9 are all palindromes: 2,4,6,8 even; 1,3,5,7,9 odd
    assert even_odd_palindrome(9) == (4, 5)


def test_n_equals_10():
    # 10 is not a palindrome
    assert even_odd_palindrome(10) == (4, 5)


def test_n_equals_11():
    assert even_odd_palindrome(11) == (4, 6)


def test_n_equals_22():
    # even palindromes: 2,4,6,8,22 -> 5
    # odd palindromes: 1,3,5,7,9,11 -> 6
    assert even_odd_palindrome(22) == (5, 6)


def test_two_digit_boundary_99():
    # even palindromes: 2,4,6,8, 22,44,66,88 -> 8
    # odd palindromes: 1,3,5,7,9, 11,33,55,77,99 -> 10
    assert even_odd_palindrome(99) == (8, 10)


def test_n_equals_100():
    assert even_odd_palindrome(100) == (8, 10)


def test_n_equals_101():
    # 101 is an odd palindrome
    assert even_odd_palindrome(101) == (8, 11)


def test_n_equals_111():
    # 111 odd palindrome
    assert even_odd_palindrome(111) == (8, 12)


def test_n_equals_121():
    # 121 odd palindrome
    assert even_odd_palindrome(121) == (8, 13)


def test_n_equals_202():
    # even: 2,4,6,8 (4) + 22,44,66,88 (4) + 202 (1) = 9
    # odd: 1,3,5,7,9 (5) + 11,33,55,77,99 (5) + 101,111,121,131,141,151,161,171,181,191 (10) = 20
    assert even_odd_palindrome(202) == (9, 20)


def test_n_equals_200():
    # 202 excluded
    assert even_odd_palindrome(200) == (8, 20)


def test_n_equals_1000():
    assert even_odd_palindrome(1000) == (48, 60)


def test_return_type_is_tuple():
    result = even_odd_palindrome(12)
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_counts_are_integers():
    e, o = even_odd_palindrome(50)
    assert isinstance(e, int) and isinstance(o, int)


def test_even_count_matches_first_element():
    # ensure ordering: first element = even palindromes
    assert even_odd_palindrome(2)[0] == 1
    assert even_odd_palindrome(2)[1] == 1


def test_matches_bruteforce_for_range():
    def is_pal(x):
        return str(x) == str(x)[::-1]

    for n in (5, 17, 33, 47, 99, 100, 111, 150, 199, 250, 333, 500, 777, 1000):
        ev = sum(1 for i in range(1, n + 1) if is_pal(i) and i % 2 == 0)
        od = sum(1 for i in range(1, n + 1) if is_pal(i) and i % 2 == 1)
        assert even_odd_palindrome(n) == (ev, od)
