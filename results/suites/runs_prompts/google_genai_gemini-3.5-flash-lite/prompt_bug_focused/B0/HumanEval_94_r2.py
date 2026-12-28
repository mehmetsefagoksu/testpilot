import pytest
from solution import skjkasdkd


def test_example_1():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    # Largest prime is 181, sum of digits is 1 + 8 + 1 = 10
    assert skjkasdkd(lst) == 10


def test_example_2():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    # Largest prime is 4597, sum of digits is 4 + 5 + 9 + 7 = 25
    assert skjkasdkd(lst) == 25


def test_example_3():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    # Largest prime is 5107, sum of digits is 5 + 1 + 0 + 7 = 13
    assert skjkasdkd(lst) == 13


def test_example_4():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    # Primes present: 71, 5, 83, 5. Largest prime is 83, sum of digits = 8 + 3 = 11
    assert skjkasdkd(lst) == 11


def test_example_5():
    lst = [0, 81, 12, 3, 1, 21]
    # Primes present: 3. Largest prime is 3, sum of digits = 3
    assert skjkasdkd(lst) == 3


def test_example_6():
    lst = [0, 8, 1, 2, 1, 7]
    # Primes present: 2, 7. Largest prime is 7, sum of digits = 7
    assert skjkasdkd(lst) == 7


def test_prime_edges_around_two():
    # 2 is the smallest prime. Test 0, 1, 2, 3.
    # 0 and 1 are not primes. 2 and 3 are primes. Largest prime is 3.
    assert skjkasdkd([0, 1, 2, 3]) == 3


def test_prime_checking_logic():
    # Test numbers that could trick bad primality implementations:
    # 4 is not prime, 5 is prime, 9 is not prime, 25 is not prime.
    assert skjkasdkd([4, 9, 25, 5]) == 5


def test_multiple_digits_prime():
    # 11 -> sum of digits = 2
    assert skjkasdkd([2, 3, 5, 7, 11]) == 2


def test_zero_as_maxx_initial_state():
    # If no primes are found, maxx remains 0. sum(int(digit) for digit in str(0)) is 0.
    # Note: 0 and 1 are technically not prime, but what if list has only non-primes?
    # According to the implementation, `maxx` starts at 0. If no `lst[i] > maxx and isPrime(lst[i])` triggers,
    # maxx stays 0, and sum of digits of '0' is 0.
    assert skjkasdkd([0, 1, 4, 6, 8, 9]) == 0


def test_negative_numbers_and_non_primes():
    # Negative numbers and 1 should not be considered prime by isPrime or at least not update maxx > 0.
    # Note: isPrime(-5) with range(2, int((-5)**0.5)+1) is empty, returning True,
    # but `lst[i] > maxx` (-5 > 0) is False, so it won't become maxx.
    assert skjkasdkd([-5, -3, 0, 1, 4]) == 0


def test_single_element_prime():
    assert skjkasdkd([13]) == 4


def test_single_element_non_prime():
    assert skjkasdkd([4]) == 0
