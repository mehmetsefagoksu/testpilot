import pytest
from solution import skjkasdkd


def test_example_one():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_example_two():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_example_three():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_example_four():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_example_five():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_example_six():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


def test_single_prime_two():
    assert skjkasdkd([2]) == 2


def test_five_is_prime():
    assert skjkasdkd([5]) == 5


def test_single_digit_primes():
    assert skjkasdkd([3, 5, 7, 2, 4, 6, 0, 1]) == 7
    assert skjkasdkd([0, 1, 2, 9]) == 2


def test_largest_prime_not_last_element():
    assert skjkasdkd([13, 4, 6, 8]) == 4


def test_no_primes_returns_zero():
    assert skjkasdkd([0, 1, 4, 6, 8, 9]) == 0
    assert skjkasdkd([1, 4, 6, 8, 9]) == 0


def test_duplicate_primes_same_result():
    assert skjkasdkd([11, 11, 11]) == 2


def test_negative_values_ignored():
    assert skjkasdkd([-7, -5, -1, 0, 2]) == 2


def test_only_negative_and_zero():
    assert skjkasdkd([0, -1, -2, -3]) == 0


def test_multiple_digit_digit_sum():
    assert skjkasdkd([991, 997, 47]) == 25


def test_composite_larger_than_prime():
    assert skjkasdkd([100, 17, 50, 99]) == 8


def test_prime_square_not_prime():
    assert skjkasdkd([49, 25, 121, 23]) == 5


def test_prime_near_square_boundary():
    assert skjkasdkd([9, 11, 77]) == 2


def test_large_prime():
    assert skjkasdkd([4, 6, 7919, 8]) == 26


def test_large_composite_after_prime():
    assert skjkasdkd([5000, 8191, 9999]) == 19


def test_prime_two_only_largest():
    assert skjkasdkd([2, 4, 6, 8, 10]) == 2


def test_unsorted_list_general():
    assert skjkasdkd([29, 4, 2, 11, 101, 60]) == 2


def test_composite_after_prime():
    assert skjkasdkd([7, 10000]) == 7


def test_all_even():
    assert skjkasdkd([2, 4, 6, 8, 10, 12]) == 2


def test_zero_at_start_and_prime_end():
    assert skjkasdkd([0, 31]) == 4


def test_prime_10007():
    # 10007 is prime -> 1+0+0+0+7 = 8
    assert skjkasdkd([1234, 10007, 5000]) == 8


def test_behavior_of_empty_list():
    # Implementation: maxx = 0, sum of digits of 0 -> 0
    assert skjkasdkd([]) == 0
