from solution import skjkasdkd
import pytest


def test_example_1():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    # Largest prime is 181, sum of digits = 1 + 8 + 1 = 10
    assert skjkasdkd(lst) == 10


def test_example_2():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    # Largest prime is 4597, sum of digits = 4 + 5 + 9 + 7 = 25
    assert skjkasdkd(lst) == 25


def test_example_3():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    # Largest prime is 5107, sum of digits = 5 + 1 + 0 + 7 = 13
    assert skjkasdkd(lst) == 13


def test_example_4():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    # Primes present: 71, 5, 83, 5. Largest prime is 83, sum of digits = 8 + 3 = 11
    assert skjkasdkd(lst) == 11


def test_example_5():
    lst = [0, 81, 12, 3, 1, 21]
    # Primes present: 3. Largest prime is 3, sum of digits = 3
    assert skjkasdkd(lst) == 3


def test_example_6():
    lst = [0, 8, 1, 2, 1, 7]
    # Primes present: 2, 7. Largest prime is 7, sum of digits = 7
    assert skjkasdkd(lst) == 7


def test_prime_boundary_two():
    # 2 is the smallest prime. Since maxx starts at 0, 2 should be captured.
    assert skjkasdkd([0, 1, 2]) == 2


def test_prime_boundary_one_and_zero():
    # 0 and 1 are not prime. If list contains only non-primes (or only 0/1),
    # maxx remains 0, and sum of digits of 0 is 0.
    assert skjkasdkd([0, 1]) == 0


def test_negative_numbers():
    # Negative numbers and zero should not be considered prime.
    assert skjkasdkd([-5, -3, 0, 1]) == 0


def test_multiple_primes_comparison():
    # Ensures the maximum prime is correctly found when multiple primes exist.
    # Primes: 3, 11, 7. Max is 11, sum of digits = 1 + 1 = 2.
    assert skjkasdkd([3, 11, 7, 4, 6]) == 2


def test_prime_with_multi_digit_sum():
    # Prime 19: sum of digits = 1 + 9 = 10
    assert skjkasdkd([2, 5, 19, 13]) == 1


def test_composite_numbers_only():
    # Only composites and non-primes
    assert skjkasdkd([4, 6, 8, 9, 12, 15]) == 0
