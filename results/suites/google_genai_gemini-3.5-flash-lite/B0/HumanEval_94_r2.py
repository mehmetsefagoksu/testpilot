from solution import *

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
    # Largest prime is 83, sum of digits = 8 + 3 = 11
    assert skjkasdkd(lst) == 11

def test_example_5():
    lst = [0, 81, 12, 3, 1, 21]
    # Largest prime is 3, sum of digits = 3
    assert skjkasdkd(lst) == 3

def test_example_6():
    lst = [0, 8, 1, 2, 1, 7]
    # Largest prime is 7, sum of digits = 7
    assert skjkasdkd(lst) == 7

def test_single_prime():
    # If the list contains a single prime
    assert skjkasdkd([11]) == 2

def test_no_primes_or_all_less_than_two():
    # When no prime is found larger than initial maxx (0),
    # maxx remains 0, and sum of digits of 0 is 0.
    assert skjkasdkd([0, 1, 4, 6, 8, 9]) == 0

def test_prime_with_multiple_digits_large_sum():
    # 997 is a prime, sum of digits = 9 + 9 + 7 = 25
    assert skjkasdkd([2, 3, 5, 7, 997]) == 25
