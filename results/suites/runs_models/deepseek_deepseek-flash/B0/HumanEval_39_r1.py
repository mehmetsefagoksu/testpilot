import pytest

from solution import prime_fib


def test_first_value():
    assert prime_fib(1) == 2


def test_second_value():
    assert prime_fib(2) == 3


def test_third_value():
    assert prime_fib(3) == 5


def test_fourth_value():
    assert prime_fib(4) == 13


def test_fifth_value():
    assert prime_fib(5) == 89


def test_sixth_value():
    assert prime_fib(6) == 233


def test_seventh_value():
    assert prime_fib(7) == 1597


def test_eighth_value():
    assert prime_fib(8) == 28657


def test_ninth_value():
    assert prime_fib(9) == 514229


def test_tenth_value():
    assert prime_fib(10) == 433494437


def test_sequence_is_increasing():
    values = [prime_fib(i) for i in range(1, 9)]
    assert all(a < b for a, b in zip(values, values[1:]))


def test_repeated_calls_are_consistent():
    assert prime_fib(5) == prime_fib(5) == 89
    assert prime_fib(3) == prime_fib(3) == 5
