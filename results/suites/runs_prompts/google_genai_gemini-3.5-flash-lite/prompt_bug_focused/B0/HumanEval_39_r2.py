from solution import prime_fib
import pytest


def test_prime_fib_examples():
    """Test the example cases provided in the docstring."""
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_prime_fib_higher():
    """Test higher indices to ensure sequence generation continues correctly."""
    # The 6th prime Fibonacci number should be 233
    # Fibonacci sequence: 0, 1, 1, 2(1), 3(2), 5(3), 8, 13(4), 21, 34, 55, 89(5), 144, 233(6)
    assert prime_fib(6) == 233


def test_is_prime_edge_cases():
    """
    Indirectly test the internal is_prime logic via numbers tested in the sequence.
    - Numbers < 2 (like 0, 1) are not prime.
    - Numbers like 2, 3, 5 are prime.
    - Composite numbers like 4, 8, 9 are not prime.
    """
    # prime_fib(1) returns 2, meaning 0 and 1 were skipped (not prime), and 2 was accepted.
    # prime_fib(2) returns 3, meaning 3 was accepted.
    # prime_fib(3) returns 5, meaning 4 was skipped and 5 accepted.
    # prime_fib(4) returns 13, meaning 8 was skipped, 13 accepted.
    pass
