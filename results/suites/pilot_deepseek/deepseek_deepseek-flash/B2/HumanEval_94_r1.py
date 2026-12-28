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


def test_empty_list():
    assert skjkasdkd([]) == 0


def test_single_prime():
    assert skjkasdkd([7]) == 7


def test_single_composite():
    assert skjkasdkd([4]) == 0


def test_all_composites_no_one():
    assert skjkasdkd([4, 6, 8, 9, 10]) == 0


def test_zero_and_one_only():
    assert skjkasdkd([0, 1, 0, 1]) == 1


def test_negative_numbers_ignored():
    assert skjkasdkd([-5, -3, -2, 2]) == 2


def test_only_negatives():
    assert skjkasdkd([-7, -11, -13]) == 0


def test_two():
    assert skjkasdkd([0, 2]) == 2


def test_largest_prime_first():
    assert skjkasdkd([97, 2, 3, 5]) == 16


def test_largest_prime_last():
    assert skjkasdkd([2, 3, 5, 97]) == 16


def test_square_of_prime_is_not_prime():
    assert skjkasdkd([25, 49]) == 0


def test_squares_with_smaller_prime():
    assert skjkasdkd([25, 23]) == 5


def test_digit_sum_minus_one_quirk():
    # The implementation treats 1 as prime when it is the only candidate above 0
    assert skjkasdkd([1]) == 1
    assert skjkasdkd([1, 4, 6]) == 1
    assert skjkasdkd([0, 1, 0]) == 1


def test_prime_greater_than_one_beats_one():
    assert skjkasdkd([1, 2]) == 2
    assert skjkasdkd([2, 1]) == 2


def test_duplicate_negative_values():
    assert skjkasdkd([-1, -1, 3]) == 3


def test_large_prime():
    assert skjkasdkd([9973, 12, 4]) == 28
