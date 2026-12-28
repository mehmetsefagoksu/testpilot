from solution import *


def test_docstring_examples():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_more_values():
    # 6th prime Fibonacci number: 233
    assert prime_fib(6) == 233
    # 7th: 1597
    assert prime_fib(7) == 1597
    # 8th: 28657 (F23)
    assert prime_fib(8) == 28657


def test_first_value_is_two():
    assert prime_fib(1) == 2


def test_second_value_is_three():
    assert prime_fib(2) == 3


def test_sequence_is_strictly_increasing():
    values = [prime_fib(i) for i in range(1, 8)]
    for a, b in zip(values, values[1:]):
        assert a < b


def test_values_are_fibonacci_numbers():
    fibs = [0, 1]
    while len(fibs) < 40:
        fibs.append(fibs[-1] + fibs[-2])
    for i in range(1, 8):
        assert prime_fib(i) in fibs


def test_values_are_prime():
    for i in range(1, 8):
        p = prime_fib(i)
        assert p >= 2
        for k in range(2, int(p ** 0.5) + 1):
            assert p % k != 0


def test_repeated_calls_are_consistent():
    first = prime_fib(4)
    assert prime_fib(4) == first == 13
