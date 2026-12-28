from solution import *


def test_examples():
    assert skjkasdkd([0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3]) == 10
    assert skjkasdkd([1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1]) == 25
    assert skjkasdkd([1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3]) == 13
    assert skjkasdkd([0,724,32,71,99,32,6,0,5,91,83,0,5,6]) == 11
    assert skjkasdkd([0,81,12,3,1,21]) == 3
    assert skjkasdkd([0,8,1,2,1,7]) == 7


def test_negative_values_never_counted_as_primes():
    assert skjkasdkd([-5, -7, -11, -13, 0, 1]) == 1
    assert skjkasdkd([-11, 0, 1]) == 1
    assert skjkasdkd([-13, 4, 9, 6]) == 0


def test_single_prime():
    assert skjkasdkd([2]) == 2
    assert skjkasdkd([7]) == 7
    assert skjkasdkd([97]) == 16


def test_empty_list():
    assert skjkasdkd([]) == 0


def test_only_composites():
    assert skjkasdkd([4, 6, 8, 9, 10]) == 0


def test_all_zeros_or_ones():
    assert skjkasdkd([0, 0, 0]) == 0
    assert skjkasdkd([1, 1, 1]) == 1


def test_largest_prime_chosen_not_last_or_first():
    # 101 is the largest prime though not at an end
    assert skjkasdkd([101, 4, 6, 1000, 97]) == 2


def test_prime_digit_sum_with_many_digits():
    assert skjkasdkd([2, 999983]) == 47


def test_duplicates_of_largest_prime():
    assert skjkasdkd([13, 13, 13, 4]) == 4
