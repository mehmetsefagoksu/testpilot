import pytest
from solution import *


def test_examples():
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_single_prime():
    assert skjkasdkd([2]) == 2
    assert skjkasdkd([3]) == 3
    assert skjkasdkd([11]) == 2
    assert skjkasdkd([97]) == 16


def test_no_primes_returns_zero():
    assert skjkasdkd([]) == 0
    assert skjkasdkd([0, 0, 0]) == 0
    assert skjkasdkd([1]) == 0
    assert skjkasdkd([1, 0, 1]) == 0
    assert skjkasdkd([4, 6, 8, 9, 10]) == 0
    assert skjkasdkd([-3, -5, -7]) == 0


def test_composites_ignored():
    assert skjkasdkd([4, 6, 8, 9, 10, 12]) == 0
    assert skjkasdkd([12, 13, 14]) == 4
    assert skjkasdkd([25, 49, 121]) == 0
    assert skjkasdkd([100, 101, 102]) == 2


def test_only_largest_prime_matters():
    assert skjkasdkd([2, 3, 5, 7]) == 7
    assert skjkasdkd([7, 5, 3, 2]) == 7
    assert skjkasdkd([13, 17, 19, 11]) == 10  # 19 -> 1+9
    assert skjkasdkd([97, 89, 83]) == 16  # 97 -> 9+7


def test_digit_sum_large_prime():
    # 104729 is prime, sum of digits = 1+0+4+7+2+9 = 23
    assert skjkasdkd([104729]) == 23


def test_negatives_and_zero():
    assert skjkasdkd([-1, -2, -3, -5]) == 0
    assert skjkasdkd([-7, 0, 1, 2]) == 2


def test_duplicates_do_not_change_result():
    assert skjkasdkd([2, 2, 2, 2]) == 2
    assert skjkasdkd([7, 7, 7, 5, 5]) == 7


def test_boundary_values():
    # 1 is not prime
    assert skjkasdkd([1, 2]) == 2
    # 0 and 1 only
    assert skjkasdkd([0, 1]) == 0
    # 2 is the smallest prime
    assert skjkasdkd([0, 1, 2]) == 2
    # 4 is composite, 3 is prime
    assert skjkasdkd([4, 3]) == 3
