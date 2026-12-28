from solution import *


def test_prime_fib_first_values():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_prime_fib_sixth_value():
    assert prime_fib(6) == 233


def test_prime_fib_seventh_value():
    assert prime_fib(7) == 1597


def test_prime_fib_eighth_value():
    assert prime_fib(8) == 28657


def test_prime_fib_ninth_value():
    assert prime_fib(9) == 514229


def test_prime_fib_tenth_value():
    assert prime_fib(10) == 433494437


def test_prime_fib_returns_integers():
    for n in range(1, 11):
        result = prime_fib(n)
        assert isinstance(result, int)


def test_prime_fib_is_strictly_increasing():
    results = [prime_fib(n) for n in range(1, 11)]
    assert results == sorted(results)
    assert len(set(results)) == len(results)


def test_prime_fib_all_results_are_prime():
    for n in range(1, 11):
        p = prime_fib(n)
        assert p >= 2
        for k in range(2, int(p ** 0.5) + 1):
            assert p % k != 0


def test_prime_fib_n1_boundary():
    assert prime_fib(1) == 2


def test_prime_fib_does_not_exhaust_state_between_calls():
    # Repeated calls should return identical values.
    assert prime_fib(4) == 13
    assert prime_fib(4) == 13
    assert prime_fib(1) == 2
    assert prime_fib(5) == 89
    assert prime_fib(2) == 3
