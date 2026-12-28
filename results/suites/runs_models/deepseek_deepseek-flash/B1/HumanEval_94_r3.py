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


def test_single_prime():
    assert skjkasdkd([2]) == 2
    assert skjkasdkd([3]) == 3


def test_single_large_prime():
    assert skjkasdkd([13]) == 4


def test_empty_list():
    assert skjkasdkd([]) == 0


def test_all_non_prime():
    assert skjkasdkd([0, 1, 4, 6, 8, 9, 10]) == 1


def test_all_zeros():
    assert skjkasdkd([0, 0, 0]) == 0


def test_all_ones():
    assert skjkasdkd([1, 1, 1]) == 1


def test_negatives_and_zero():
    assert skjkasdkd([-1, -2, -3, 0]) == 0


def test_negatives_with_primes():
    assert skjkasdkd([-7, -5, 2, -3]) == 2


def test_negatives_ignored():
    assert skjkasdkd([-11, 5, 4]) == 5


def test_largest_prime_is_repeated():
    assert skjkasdkd([2, 5, 5, 7, 7, 3]) == 7


def test_prime_appears_after_composites():
    assert skjkasdkd([4, 6, 8, 9, 10, 11]) == 2


def test_order_independent():
    assert skjkasdkd([11, 10, 9, 8, 6, 4]) == 2


def test_two_digit_prime():
    assert skjkasdkd([97, 4, 6]) == 16
    assert skjkasdkd([89, 83]) == 17


def test_three_digit_prime():
    assert skjkasdkd([1, 997, 998]) == 25


def test_large_single_prime():
    assert skjkasdkd([1013]) == 5


def test_prime_with_zero_digits():
    assert skjkasdkd([1009]) == 10


def test_prime_not_last():
    assert skjkasdkd([23, 4, 6, 8]) == 5


def test_primes_and_composites_mixed():
    assert skjkasdkd([2, 3, 5, 7, 11, 13, 4, 6, 8, 9]) == 4


def test_power_of_two_composites():
    assert skjkasdkd([16, 32, 64, 128]) == 0


def test_zero_then_prime():
    assert skjkasdkd([0, 2]) == 2


def test_duplicate_max_prime():
    assert skjkasdkd([17, 17, 17]) == 8


def test_returns_int():
    assert isinstance(
        skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]),
        int,
    )
