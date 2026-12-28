from solution import *


def test_example1():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_example2():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_example3():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_example4():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_example5():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_example6():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


def test_single_prime():
    assert skjkasdkd([2]) == 2


def test_single_composite():
    # no prime found -> largest prime stays 0 -> digit sum 0
    assert skjkasdkd([4]) == 0


def test_smallest_prime_value():
    assert skjkasdkd([1, 2, 4, 6, 8, 9]) == 2


def test_largest_prime_picked_not_last():
    assert skjkasdkd([97, 4, 6, 8]) == 16


def test_largest_prime_at_start_and_end():
    assert skjkasdkd([89, 2, 3, 5]) == 17
    assert skjkasdkd([2, 3, 5, 89]) == 17


def test_one_acts_as_prime_when_no_larger_prime():
    # 1 is accepted by the implementation (loop body of isPrime never runs)
    assert skjkasdkd([0, 1, 4, 6, 8, 9, 10, 12]) == 1


def test_empty_list():
    assert skjkasdkd([]) == 0


def test_zeros_and_ones():
    assert skjkasdkd([0, 1, 1, 0]) == 1
    assert skjkasdkd([0, 0, 0]) == 0


def test_square_of_prime_is_not_prime():
    # 49 = 7*7 and 121 = 11*11 must be rejected
    assert skjkasdkd([49, 121, 4, 9, 25]) == 0


def test_prime_just_below_a_composite():
    assert skjkasdkd([25, 23, 24]) == 5


def test_large_prime_digit_sum():
    # 1009 is prime, digit sum 10
    assert skjkasdkd([1009, 1008]) == 10


def test_maxx_init_zero_means_primes_only_above_zero():
    assert skjkasdkd([1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29]) == 11
