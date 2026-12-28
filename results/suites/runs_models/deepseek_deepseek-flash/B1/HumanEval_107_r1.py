from solution import *


def test_n_equals_1():
    # only palindrome is 1 (odd)
    assert even_odd_palindrome(1) == (0, 1)


def test_n_equals_2():
    # palindromes: 1, 2
    assert even_odd_palindrome(2) == (1, 1)


def test_example_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_n_equals_4():
    # palindromes: 1, 2, 3, 4
    assert even_odd_palindrome(4) == (2, 2)


def test_n_equals_9():
    # 1..9 all palindromes: 4 even (2,4,6,8), 5 odd (1,3,5,7,9)
    assert even_odd_palindrome(9) == (4, 5)


def test_n_equals_10():
    # 10 is not a palindrome
    assert even_odd_palindrome(10) == (4, 5)


def test_example_12():
    assert even_odd_palindrome(12) == (4, 6)


def test_n_equals_22():
    # adds 11 (odd) and 22 (even) to the 1..9 set -> (5, 6)
    assert even_odd_palindrome(22) == (5, 6)


def test_n_equals_100():
    # evens: 2,4,6,8,22,44,66,88 -> 8
    # odds: 1,3,5,7,9,11,33,55,77,99 -> 10
    assert even_odd_palindrome(100) == (8, 10)


def test_returns_tuple():
    result = even_odd_palindrome(5)
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_returns_int_values():
    result = even_odd_palindrome(7)
    assert all(isinstance(v, int) for v in result)


def test_counts_are_increasing_and_bounded():
    for n in range(1, 200):
        even, odd = even_odd_palindrome(n)
        assert even + odd == sum(
            1 for i in range(1, n + 1) if str(i) == str(i)[::-1]
        )
        assert odd >= 1  # at least 1 is always an odd palindrome
        assert even >= 0


def test_monotonic_growth():
    prev_even, prev_odd = even_odd_palindrome(1)
    for n in range(2, 300):
        even, odd = even_odd_palindrome(n)
        assert even >= prev_even
        assert odd >= prev_odd
        assert even - prev_even in (0, 1)
        assert odd - prev_odd in (0, 1)
        prev_even, prev_odd = even, odd


def test_boundary_n_1000():
    # palindromes <= 1000
    evens = [i for i in range(1, 1001) if i % 2 == 0 and str(i) == str(i)[::-1]]
    odds = [i for i in range(1, 1001) if i % 2 == 1 and str(i) == str(i)[::-1]]
    assert even_odd_palindrome(1000) == (len(evens), len(odds))


def test_n_equals_1000_exact():
    # Even: 1-digit 2,4,6,8 (4); 2-digit 22,44,66,88 (4);
    # 3-digit hundreds in {2,4,6,8} x 10 middle digits (40) -> 48 total.
    # Odd: 1-digit 1,3,5,7,9 (5); 2-digit 11,33,55,77,99 (5);
    # 3-digit hundreds in {1,3,5,7,9} x 10 middle digits (50) -> 60 total.
    assert even_odd_palindrome(1000) == (48, 60)


def test_does_not_count_non_palindromes():
    # 10, 20, 100 etc. are not counted; 101 and 111 are palindromes
    assert even_odd_palindrome(101)[1] - even_odd_palindrome(100)[1] == 1
    assert even_odd_palindrome(121)[1] - even_odd_palindrome(120)[1] == 1
    assert even_odd_palindrome(120) == even_odd_palindrome(119)


def test_single_increment_on_palindrome():
    assert even_odd_palindrome(111) == (even_odd_palindrome(110)[0], even_odd_palindrome(110)[1] + 1)
    assert even_odd_palindrome(202) == (even_odd_palindrome(201)[0] + 1, even_odd_palindrome(201)[1])
