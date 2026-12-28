from solution import *


def test_first_prime_fib():
    assert prime_fib(1) == 2


def test_second_prime_fib():
    assert prime_fib(2) == 3


def test_third_prime_fib():
    assert prime_fib(3) == 5


def test_fourth_prime_fib():
    assert prime_fib(4) == 13


def test_fifth_prime_fib():
    assert prime_fib(5) == 89


def test_sixth_prime_fib():
    assert prime_fib(6) == 233


def test_seventh_prime_fib():
    assert prime_fib(7) == 1597


def test_eighth_prime_fib():
    assert prime_fib(8) == 28657


def test_returns_int_type():
    for i in range(1, 6):
        assert isinstance(prime_fib(i), int)


def test_strictly_increasing():
    values = [prime_fib(i) for i in range(1, 6)]
    assert values == sorted(values)
    assert len(set(values)) == len(values)


def test_each_value_is_fibonacci_and_prime():
    def is_fib(x):
        a, b = 0, 1
        while b < x:
            a, b = b, a + b
        return b == x

    def is_prime(x):
        if x < 2:
            return False
        k = 2
        while k * k <= x:
            if x % k == 0:
                return False
            k += 1
        return True

    for i in range(1, 7):
        val = prime_fib(i)
        assert is_fib(val)
        assert is_prime(val)


def test_no_missing_prime_fibonacci_between():
    def is_prime(x):
        if x < 2:
            return False
        k = 2
        while k * k <= x:
            if x % k == 0:
                return False
            k += 1
        return True

    fibs = []
    a, b = 0, 1
    while b <= 1000:
        if b >= 2 and is_prime(b):
            fibs.append(b)
        a, b = b, a + b

    for i, val in enumerate(fibs, start=1):
        assert prime_fib(i) == val


def test_returns_same_value_repeatedly():
    assert prime_fib(4) == prime_fib(4)
    assert prime_fib(5) == 89
    assert prime_fib(1) == 2
