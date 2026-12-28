from solution import *


def test_prime_fib_first_documented_values():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_prime_fib_returns_int():
    assert type(prime_fib(1)) is int
    assert type(prime_fib(5)) is int


def test_prime_fib_sixth():
    assert prime_fib(6) == 233


def test_prime_fib_seventh():
    assert prime_fib(7) == 1597


def test_prime_fib_eighth():
    assert prime_fib(8) == 28657


def test_prime_fib_is_strictly_increasing():
    values = [prime_fib(i) for i in range(1, 9)]
    for a, b in zip(values, values[1:]):
        assert a < b


def test_prime_fib_all_values_are_prime():
    def is_prime(p):
        if p < 2:
            return False
        k = 2
        while k * k <= p:
            if p % k == 0:
                return False
            k += 1
        return True

    for i in range(1, 9):
        assert is_prime(prime_fib(i))


def test_prime_fib_all_values_are_fibonacci_numbers():
    fibs = [0, 1]
    while fibs[-1] < 30000:
        fibs.append(fibs[-1] + fibs[-2])
    fib_set = set(fibs)

    for i in range(1, 9):
        assert prime_fib(i) in fib_set


def test_prime_fib_repeated_calls_are_consistent():
    assert prime_fib(3) == prime_fib(3) == 5
    assert prime_fib(1) == 2
    assert prime_fib(5) == 89


def test_prime_fib_is_first_fibonacci_prime_in_order():
    # the n-th value must be the n-th Fibonacci prime in increasing order
    fibs = [0, 1]
    while fibs[-1] < 30000:
        fibs.append(fibs[-1] + fibs[-2])

    def is_prime(p):
        if p < 2:
            return False
        k = 2
        while k * k <= p:
            if p % k == 0:
                return False
            k += 1
        return True

    fib_primes = [x for x in fibs if is_prime(x)]
    assert fib_primes[:8] == [prime_fib(i) for i in range(1, 9)]
