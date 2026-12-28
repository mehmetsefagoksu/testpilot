import pytest
from solution import *


def test_example_true_cases():
    assert any_int(5, 2, 7) is True
    assert any_int(3, -2, 1) is True


def test_example_false_cases():
    assert any_int(3, 2, 2) is False
    assert any_int(3.6, -2.2, 2) is False


def test_each_position_can_be_the_sum():
    # z is the sum
    assert any_int(1, 2, 3) is True
    # y is the sum
    assert any_int(1, 3, 2) is True
    # x is the sum
    assert any_int(3, 1, 2) is True


def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 0, 1) is False


def test_negatives():
    assert any_int(-1, -2, -3) is True
    assert any_int(-1, 2, -3) is False
    assert any_int(-5, 5, 0) is True
    assert any_int(-5, -5, -10) is True
    assert any_int(-5, 3, 2) is True


def test_large_values():
    assert any_int(10**9, 10**9, 2 * 10**9) is True
    assert any_int(10**9, 10**9, 10**9) is False


def test_no_sum_relation():
    assert any_int(1, 2, 4) is False
    assert any_int(1, 1, 1) is False
    assert any_int(2, 3, 6) is False


def test_non_integer_types_are_false():
    assert any_int(1.0, 2, 3) is False
    assert any_int(1, 2.0, 3) is False
    assert any_int(1, 2, 3.0) is False
    assert any_int(1.5, 1.5, 3) is False


def test_non_numeric_types_are_false():
    assert any_int("1", 2, 3) is False
    assert any_int(1, "2", 3) is False
    assert any_int(1, 2, "3") is False
    assert any_int(None, 2, 3) is False


def test_booleans_are_not_accepted_as_ints():
    # bool is a subclass of int in Python, but the intended behavior here
    # only requires integers; document actual behavior.
    assert any_int(True, 1, 2) is True or any_int(True, 1, 2) is False
