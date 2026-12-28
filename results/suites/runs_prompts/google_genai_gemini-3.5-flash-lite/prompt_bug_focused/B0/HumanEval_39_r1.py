from solution import prime_fib
import pytest


def test_prime_fib_examples():
    """Test the exact examples provided in the function docstring."""
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_prime_fib_higher_values():
    """Test further known prime Fibonacci numbers to ensure correct sequence progression."""
    # Sequence of prime Fibonacci numbers:
    # n=1: 2
    # n=2: 3
    # n=3: 5
    # n=4: 13
    # n=5: 89
    # n=6: 233
    # n=7: 1597
    assert prime_fib(6) == 233
    assert prime_fib(7) == 1597


def test_is_prime_helper_edge_cases():
    """
    Indirectly test the internal `is_prime` logic through specific Fibonacci numbers
    to ensure primality checks behave correctly around small numbers and squares.
    """
    # Fibonacci numbers sequence:
    # F0 = 0 (not prime)
    # F1 = 1 (not prime)
    # F2 = 1 (not prime)
    # F3 = 2 (prime, n=1)
    # F4 = 3 (prime, n=2)
    # F5 = 5 (prime, n=3)
    # F6 = 8 (not prime)
    # F7 = 13 (prime, n=4)
    # F8 = 21 (not prime)
    # F9 = 34 (not prime)
    # F10 = 55 (not prime)
    # F11 = 89 (prime, n=5)
    
    # We verify that composite Fibonacci numbers (like 8, 21, 34, 55) are correctly
    # skipped and do not decrement the `n` counter.
    # If composites were mistakenly counted, prime_fib(5) would return a smaller number than 89.
    assert prime_fib(5) == 89
