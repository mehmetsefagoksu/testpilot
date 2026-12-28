from solution import *


def test_example_1():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_example_2():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_example_3():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_example_4():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_example_5():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_example_6():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


def test_single_prime_two():
    assert skjkasdkd([2]) == 2


def test_single_prime_large():
    assert skjkasdkd([97]) == 16


def test_prime_at_end():
    assert skjkasdkd([4, 6, 8, 9, 11]) == 2


def test_prime_at_begining_and_end():
    assert skjkasdkd([13, 4, 6, 29]) == 11


def test_largest_prime_is_first():
    assert skjkasdkd([47, 2, 3, 5]) == 11


def test_repeated_primes():
    assert skjkasdkd([7, 7, 7]) == 7


def test_no_primes_returns_zero():
    assert skjkasdkd([0, 1, 4, 6, 8, 9, 10]) == 0


def test_empty_list():
    assert skjkasdkd([]) == 0


def test_only_non_primes_and_negatives():
    assert skjkasdkd([-5, -2, 0, 1, 4, 9]) == 0


def test_negatives_ignored():
    assert skjkasdkd([-7, -11, 2, 4]) == 2


def test_one_not_prime():
    assert skjkasdkd([1]) == 0


def test_zero_not_prime():
    assert skjkasdkd([0]) == 0


def test_prime_square_composite():
    assert skjkasdkd([49, 25, 121]) == 0


def test_prime_product_composite():
    assert skjkasdkd([15, 21, 35, 77]) == 0


def test_multiple_primes_picks_largest():
    assert skjkasdkd([2, 3, 5, 7, 11, 13]) == 4


def test_digit_sum_of_digits():
    assert skjkasdkd([19]) == 10


def test_prime_with_zero_digits():
    assert skjkasdkd([101]) == 2


def test_prime_with_repeated_digits():
    assert skjkasdkd([1111111111111111111]) == 19


def test_large_composite_ignored():
    assert skjkasdkd([1000000, 1000003]) == 4
