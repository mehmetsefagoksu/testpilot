from solution import skjkasdkd
import pytest


def test_example_1():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    # Largest prime is 181, sum of digits = 1 + 8 + 1 = 10
    assert skjkasdkd(lst) == 10


def test_example_2():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    # Largest prime is 4597, sum of digits = 4 + 5 + 9 + 7 = 25
    assert skjkasdkd(lst) == 25


def test_example_3():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    # Largest prime is 5107, sum of digits = 5 + 1 + 0 + 7 = 13
    assert skjkasdkd(lst) == 13


def test_example_4():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    # Primes present: 71, 5, 83, 5. Largest prime is 83, sum of digits = 8 + 3 = 11
    assert skjkasdkd(lst) == 11


def test_example_5():
    lst = [0, 81, 12, 3, 1, 21]
    # Primes: 3. Largest prime is 3, sum of digits = 3
    assert skjkasdkd(lst) == 3


def test_example_6():
    lst = [0, 8, 1, 2, 1, 7]
    # Primes: 2, 7. Largest prime is 7, sum of digits = 7
    assert skjkasdkd(lst) == 7


def test_no_primes():
    # If no primes are found, maxx remains 0. sum of digits of 0 is 0.
    assert skjkasdkd([0, 1, 4, 6, 8, 9, 10, 12, 15]) == 0


def test_negative_numbers_and_zero():
    # Negative numbers and zero/one should not be considered prime
    # (Though isPrime(2) works, negative inputs are handled by `isPrime` returning True
    # for <= 1 if not carefully guarded, but here lst[i] > maxx checks for > 0 initially since maxx = 0).
    # Let's check with numbers <= 1.
    assert skjkasdkd([-5, -3, 0, 1]) == 0


def test_single_prime():
    assert skjkasdkd([11]) == 2


def test_prime_two():
    # 2 is the smallest prime
    assert skjkasdkd([2]) == 2


def test_composite_larger_than_prime():
    # Ensures that a larger composite number does not replace a smaller prime
    assert skjkasdkd([7, 9]) == 7


def test_multiple_same_largest_prime():
    assert skjkasdkd([13, 13, 5]) == 4
