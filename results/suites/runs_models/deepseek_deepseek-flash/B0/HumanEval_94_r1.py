import pytest
from solution import skjkasdkd


def test_examples_from_docstring():
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_single_prime_elements():
    assert skjkasdkd([2]) == 2
    assert skjkasdkd([3]) == 3
    assert skjkasdkd([5]) == 5
    assert skjkasdkd([7]) == 7
    assert skjkasdkd([97]) == 16


def test_multiple_primes_returns_largest():
    assert skjkasdkd([2, 3, 5, 7, 11, 13]) == 4  # 13 -> 1+3
    assert skjkasdkd([13, 11, 7, 5, 3, 2]) == 4
    assert skjkasdkd([2, 101, 11]) == 2  # 101 -> 1+0+1


def test_largest_prime_not_first_or_last():
    assert skjkasdkd([1, 4, 6, 29, 8, 9, 10]) == 11  # 29 -> 2+9
    assert skjkasdkd([4, 6, 8, 997, 1, 9]) == 25  # 997 -> 9+9+7


def test_no_primes_returns_zero_digit_sum():
    # maxx stays 0, str(0) -> "0", sum -> 0
    assert skjkasdkd([0, 1]) == 0
    assert skjkasdkd([1, 4, 6, 8, 9, 10]) == 0
    assert skjkasdkd([4, 6, 8, 9]) == 0


def test_empty_list():
    assert skjkasdkd([]) == 0


def test_negatives_are_ignored():
    assert skjkasdkd([-7, -5, -3, -2, -1, 0]) == 0
    assert skjkasdkd([-11, -7, 3, -1]) == 3
    assert skjkasdkd([-2, 2]) == 2


def test_zero_and_one_are_not_prime():
    assert skjkasdkd([0, 0, 0]) == 0
    assert skjkasdkd([1, 1, 1]) == 0
    assert skjkasdkd([0, 1, 0, 1]) == 0


def test_composite_numbers_are_ignored():
    assert skjkasdkd([4, 6, 8, 9, 10, 12, 15, 21, 25, 49, 121]) == 0
    assert skjkasdkd([4, 6, 8, 9, 11]) == 2  # 11 -> 1+1


def test_squares_of_primes_are_not_prime():
    assert skjkasdkd([4, 9, 25, 49, 121, 169]) == 0
    assert skjkasdkd([4, 9, 25, 49, 121, 169, 2]) == 2


def test_large_prime_at_boundary():
    assert skjkasdkd([1, 2, 4, 8, 16, 17]) == 8  # 17 -> 1+7
    assert skjkasdkd([1, 2, 4, 8, 16, 15]) == 2  # 15 composite, max prime 2


def test_larger_primes():
    assert skjkasdkd([2, 7919]) == 26  # 7919 -> 7+9+1+9
    assert skjkasdkd([104729]) == 23  # 1+0+4+7+2+9


def test_duplicate_largest_prime():
    assert skjkasdkd([7, 7, 7]) == 7
    assert skjkasdkd([181, 5, 181]) == 10


def test_mixed_unsorted():
    assert skjkasdkd([100, 99, 98, 97, 96]) == 16  # 97 -> 16
    assert skjkasdkd([50, 47, 48, 43]) == 11  # 47 -> 4+7
