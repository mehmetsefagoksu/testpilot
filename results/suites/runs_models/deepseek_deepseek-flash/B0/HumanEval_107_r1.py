from solution import *


def test_n_equals_1():
    assert even_odd_palindrome(1) == (0, 1)


def test_n_equals_2():
    assert even_odd_palindrome(2) == (1, 1)


def test_example_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_example_12():
    assert even_odd_palindrome(12) == (4, 6)


def test_small_range_9():
    # 1..9: evens 2,4,6,8 -> 4; odds 1,3,5,7,9 -> 5
    assert even_odd_palindrome(9) == (4, 5)


def test_up_to_10():
    # adds 10 (not a palindrome)
    assert even_odd_palindrome(10) == (4, 5)


def test_up_to_11():
    # adds 11 (odd palindrome)
    assert even_odd_palindrome(11) == (4, 6)


def test_odd_single_digit_boundaries():
    assert even_odd_palindrome(5) == (2, 3)
    assert even_odd_palindrome(7) == (3, 4)
    assert even_odd_palindrome(8) == (4, 4)


def test_up_to_22():
    # 1..9 -> (4,5); 11 odd; 22 even -> (5,6)
    assert even_odd_palindrome(22) == (5, 6)


def test_up_to_101():
    # palindromes: 1..9, 11, 22, 33, 44, 55, 66, 77, 88, 99, 101
    # evens: 2,4,6,8,22,44,66,88 -> 8
    # odds: 1,3,5,7,9,11,33,55,77,99,101 -> 11
    assert even_odd_palindrome(101) == (8, 11)


def test_return_type_is_tuple():
    result = even_odd_palindrome(15)
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(x, int) for x in result)


def test_counts_monotonic_and_non_negative():
    prev_even, prev_odd = 0, 0
    for n in (1, 2, 5, 10, 25, 100, 999, 1000):
        even, odd = even_odd_palindrome(n)
        assert even >= 0 and odd >= 0
        assert even >= prev_even and odd >= prev_odd
        prev_even, prev_odd = even, odd


def test_upper_bound_1000():
    # Palindromes 1..999 plus 1000 not palindrome.
    # 1-digit: 1..9 -> 4 even, 5 odd
    # 2-digit: 11,22,...,99 -> 4 even (22,44,66,88), 5 odd (11,33,55,77,99)
    # 3-digit: aba from 101..999:
    #   even: a in {2,4,6,8} (4 choices) * b in 0..9 (10) = 40
    #   odd: a in {1,3,5,7,9} (5) * 10 = 50
    # 1000 is not palindrome.
    expected_even = 4 + 4 + 40
    expected_odd = 5 + 5 + 50
    assert even_odd_palindrome(1000) == (expected_even, expected_odd)


def test_1000_not_palindrome_included():
    assert even_odd_palindrome(1000) == even_odd_palindrome(999)
