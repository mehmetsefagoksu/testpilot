from solution import *


def test_prime_fib_docstring_examples():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_prime_fib_sixth():
    assert prime_fib(6) == 233


def test_prime_fib_seventh():
    assert prime_fib(7) == 1597


def test_prime_fib_eighth():
    assert prime_fib(8) == 28657


def test_prime_fib_skips_non_prime_fibonacci():
    # Fibonacci numbers 1, 1, 8, 21, 34, 55, 144, 377, 610, 987 are not prime
    # and must be skipped; 13 -> 89 skips 21 and 34.
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89
    assert prime_fib(3) == 5


def test_prime_fib_first_two_share_same_fibonacci_value():
    # f = [0, 1] -> 1, 1, 2 ... so 2 is the first prime Fibonacci number
    assert prime_fib(1) == 2
    assert prime_fib(1) != prime_fib(2)
