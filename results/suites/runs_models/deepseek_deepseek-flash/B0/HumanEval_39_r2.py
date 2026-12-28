import pytest
from solution import prime_fib


def test_first_five_known_values():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_next_prime_fibonacci_numbers():
    # Fibonacci: 0,1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597,2584,4181...
    assert prime_fib(6) == 233
    assert prime_fib(7) == 1597
    assert prime_fib(8) == 28657


def test_monotonic_increasing():
    prev = prime_fib(1)
    for n in range(2, 9):
        current = prime_fib(n)
        assert current > prev
        prev = current


def test_results_are_fibonacci_numbers():
    fibs = [0, 1]
    while len(fibs) < 60:
        fibs.append(fibs[-1] + fibs[-2])
    fib_set = set(fibs)
    for n in range(1, 9):
        assert prime_fib(n) in fib_set


def test_results_are_prime():
    def is_prime_value(x):
        if x < 2:
            return False
        k = 2
        while k * k <= x:
            if x % k == 0:
                return False
            k += 1
        return True

    for n in range(1, 9):
        assert is_prime_value(prime_fib(n))


def test_first_prime_fib_is_two():
    assert prime_fib(1) == 2
    assert prime_fib(1) % 2 == 0


def test_no_one_or_zero_returned():
    for n in range(1, 8):
        value = prime_fib(n)
        assert value != 0
        assert value != 1
