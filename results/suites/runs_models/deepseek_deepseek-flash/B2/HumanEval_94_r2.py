from solution import *


def test_examples():
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_empty():
    # no elements: falls back to maxx = 0, digit sum of "0" is 0
    assert skjkasdkd([]) == 0


def test_no_primes():
    # no prime present -> maxx stays 0
    assert skjkasdkd([0, 1, 4, 6, 8, 9]) == 1


def test_single_prime():
    assert skjkasdkd([0, 0, 2]) == 2
    assert skjkasdkd([97]) == 16


def test_largest_prime_last():
    assert skjkasdkd([4, 6, 8, 9, 11]) == 2


def test_largest_prime_first():
    assert skjkasdkd([11, 4, 6, 8, 9]) == 2


def test_duplicates():
    assert skjkasdkd([7, 7, 7, 7]) == 7


def test_negatives():
    assert skjkasdkd([-5, -3, -2, 0, 1]) == 1
    assert skjkasdkd([-7, -11, 5]) == 5


def test_one():
    assert skjkasdkd([1]) == 1


def test_big_prime():
    # 99991 is prime; digit sum is 9+9+9+9+1 = 37
    assert skjkasdkd([99991]) == 37


def test_composite_not_chosen():
    # 49 = 7*7, 323 = 17*19 (not prime); 31 is prime -> digit sum 4
    assert skjkasdkd([49, 323, 31]) == 4
