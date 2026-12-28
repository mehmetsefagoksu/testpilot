from solution import prime_fib
import pytest


def test_prime_fib_examples():
    """Test the examples provided in the docstring."""
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_prime_fib_larger():
    """Test a few more sequence values to ensure correctness further out."""
    # Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597
    # Primes in Fib:
    # 2 (index 4) -> 1st prime fib
    # 3 (index 5) -> 2nd prime fib
    # 5 (index 6) -> 3rd prime fib
    # 13 (index 8) -> 4th prime fib
    # 89 (index 12) -> 5th prime fib
    # 233 (index 14) -> 6th prime fib
    # 1597 (index 18) -> 7th prime fib
    assert prime_fib(6) == 233
    assert prime_fib(7) == 1597


def test_is_prime_edge_cases_via_fib():
    """
    Indirectly test the `is_prime` helper logic for numbers < 2, 
    and boundary cases like 2, 3, etc. which appear in the early Fibonacci sequence.
    0 and 1 are Fibonacci numbers but not prime, so they should be skipped.
    2 is prime (1st).
    3 is prime (2nd).
    5 is prime (3rd).
    """
    # If 0 or 1 were incorrectly considered prime, prime_fib(1) would return 0 or 1.
    assert prime_fib(1) == 2
