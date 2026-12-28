from solution import *
import pytest


def test_docstring_examples():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_first_ten():
    expected = [2, 3, 5, 13, 89, 233, 1597, 28657, 514229, 433494437]
    assert [prime_fib(i) for i in range(1, 11)] == expected


def test_more_terms():
    expected = [2, 3, 5, 13, 89, 233, 1597, 28657, 514229, 433494437, 2971215073]
    assert [prime_fib(i) for i in range(1, 12)] == expected


def test_key_values_monotonic():
    prev = prime_fib(1)
    assert prev == 2
    for i in range(2, 10):
        cur = prime_fib(i)
        assert cur > prev
        prev = cur


def test_returns_int():
    for i in range(1, 8):
        assert isinstance(prime_fib(i), int)


def test_all_are_fibonacci_numbers():
    fibs = [0, 1]
    limit = prime_fib(10)
    while fibs[-1] < limit:
        fibs.append(fibs[-1] + fibs[-2])
    for i in range(1, 11):
        assert prime_fib(i) in fibs


def test_all_are_prime():
    def is_prime(p):
        if p < 2:
            return False
        k = 2
        while k * k <= p:
            if p % k == 0:
                return False
            k += 1
        return True

    for i in range(1, 11):
        assert is_prime(prime_fib(i))


def test_cases_are_distinct():
    values = [prime_fib(i) for i in range(1, 10)]
    assert len(set(values)) == len(values)


def test_specific_index_11():
    assert prime_fib(11) == 2971215073


def test_repeated_calls_are_deterministic():
    assert prime_fib(4) == prime_fib(4) == 13
    assert prime_fib(7) == prime_fib(7) == 1597


def test_index_6_and_7():
    assert prime_fib(6) == 233
    assert prime_fib(7) == 1597
