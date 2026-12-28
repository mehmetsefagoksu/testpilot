from solution import skjkasdkd


def test_example_1():
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10


def test_example_2():
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25


def test_example_3():
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13


def test_example_4():
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11


def test_example_5():
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3


def test_example_6():
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_single_prime():
    assert skjkasdkd([2]) == 2


def test_single_composite():
    assert skjkasdkd([4]) == 0


def test_no_primes_all_zeros():
    assert skjkasdkd([0, 0, 0]) == 0


def test_no_primes_positive():
    assert skjkasdkd([4, 6, 8, 9, 10]) == 0


def test_largest_prime_is_two():
    assert skjkasdkd([1, 2, 4, 6, 8]) == 2


def test_negative_numbers():
    assert skjkasdkd([-5, -7, -100]) == 0


def test_negatives_with_prime():
    assert skjkasdkd([-7, -3, 0, 13]) == 4


def test_two_primes():
    assert skjkasdkd([3, 5]) == 5


def test_two_primes_swapped():
    assert skjkasdkd([5, 3]) == 5


def test_large_prime():
    assert skjkasdkd([1, 2, 7919]) == 26
