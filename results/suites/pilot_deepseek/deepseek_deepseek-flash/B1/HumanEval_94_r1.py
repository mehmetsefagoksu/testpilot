from solution import *


def test_examples():
    assert skjkasdkd([0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3]) == 10
    assert skjkasdkd([1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1]) == 25
    assert skjkasdkd([1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3]) == 13
    assert skjkasdkd([0,724,32,71,99,32,6,0,5,91,83,0,5,6]) == 11
    assert skjkasdkd([0,81,12,3,1,21]) == 3
    assert skjkasdkd([0,8,1,2,1,7]) == 7


def test_single_prime():
    assert skjkasdkd([2]) == 2
    assert skjkasdkd([3]) == 3
    assert skjkasdkd([7]) == 7
    assert skjkasdkd([11]) == 2
    assert skjkasdkd([97]) == 16


def test_no_prime_values():
    # when no prime (other than 1) is found, the max stays 0 -> digit sum is 0
    assert skjkasdkd([0, 4, 6, 8, 9, 10]) == 0
    assert skjkasdkd([0]) == 0
    assert skjkasdkd([4, 4, 4]) == 0


def test_one_acts_as_max_without_primes():
    # isPrime(1) returns True (empty loop), so 1 becomes the max when no larger prime exists
    assert skjkasdkd([1]) == 1
    assert skjkasdkd([0, 1, 4, 6, 8, 9, 10]) == 1
    assert skjkasdkd([1, 1, 0, 1]) == 1


def test_empty_list():
    assert skjkasdkd([]) == 0


def test_largest_prime_selected():
    assert skjkasdkd([2, 3, 5, 29, 28, 30]) == 11  # 2+9
    assert skjkasdkd([2, 3, 5, 29, 28, 30, 31, 32]) == 4  # 3+1
    assert skjkasdkd([17, 2, 3, 5]) == 8  # 1+7


def test_composites_ignored():
    assert skjkasdkd([100, 97, 98, 99]) == 16
    assert skjkasdkd([25, 49, 121, 169, 23]) == 5


def test_negative_values_ignored():
    assert skjkasdkd([-7, -3, 2]) == 2
    assert skjkasdkd([-7, -3]) == 0
    assert skjkasdkd([-11, 5, -13]) == 5


def test_duplicates():
    assert skjkasdkd([7, 7, 7, 7]) == 7
    assert skjkasdkd([2, 2, 3, 3]) == 3


def test_multiple_digit_sum():
    assert skjkasdkd([99991]) == 37   # 9+9+9+9+1
    assert skjkasdkd([10007]) == 8    # 1+0+0+0+7
    assert skjkasdkd([104729]) == 23  # 1+0+4+7+2+9


def test_prime_boundaries():
    assert skjkasdkd([2, 4]) == 2
    assert skjkasdkd([3, 4, 6]) == 3
    assert skjkasdkd([4, 9, 16, 25, 2]) == 2


def test_larger_list():
    lst = list(range(1, 100))
    # largest prime below 100 is 97 -> 9+7 = 16
    assert skjkasdkd(lst) == 16


def test_list_with_zeros_and_repeats():
    assert skjkasdkd([0, 0, 0, 0, 0]) == 0
    assert skjkasdkd([0, 0, 2, 0, 0]) == 2
