import pytest
from solution import prime_fib


def test_prime_fib_first():
    assert prime_fib(1) == 2


def test_prime_fib_second():
    assert prime_fib(2) == 3


def test_prime_fib_third():
    assert prime_fib(3) == 5


def test_prime_fib_fourth():
    assert prime_fib(4) == 13


def test_prime_fib_fifth():
    assert prime_fib(5) == 89


def test_prime_fib_sixth():
    # Sequence of prime Fibonacci numbers:
    # F(3) = 2 (1st)
    # F(4) = 3 (2nd)
    # F(5) = 5 (3rd)
    # F(7) = 13 (4th)
    # F(11) = 89 (5th)
    # F(13) = 233 (6th)
    assert prime_fib(6) == 233
