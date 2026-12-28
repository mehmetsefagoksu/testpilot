from solution import prime_fib
import pytest


def test_prime_fib_docstring_examples():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_prime_fib_higher_values():
    # Sequence of prime Fibonacci numbers:
    # 1: 2
    # 2: 3
    # 3: 5
    # 4: 13
    # 5: 89
    # 6: 233 (next prime Fibonacci after 89)
    assert prime_fib(6) == 233
    assert prime_fib(7) == 1597
