import pytest
from solution import *


def test_integer_strings():
    assert closest_integer("10") == 10
    assert closest_integer("0") == 0
    assert closest_integer("-10") == -10
    assert closest_integer("123456") == 123456
    assert closest_integer("-123456") == -123456


def test_simple_decimal():
    assert closest_integer("15.3") == 15
    assert closest_integer("15.7") == 16
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16
    assert closest_integer("0.2") == 0
    assert closest_integer("0.7") == 1
    assert closest_integer("-0.2") == 0
    assert closest_integer("-0.7") == -1


def test_equidistant_rounds_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1
    assert closest_integer("1.5") == 2
    assert closest_integer("-1.5") == -2
    assert closest_integer("2.5") == 3
    assert closest_integer("-2.5") == -3


def test_trailing_zeros_stripped_before_half_check():
    # "14.50" becomes "14.5" so the away-from-zero branch is used
    assert closest_integer("14.50") == 15
    assert closest_integer("-14.50") == -15
    assert closest_integer("0.500") == 1
    assert closest_integer("-0.500") == -1


def test_trailing_zeros_not_half():
    # "15.30" becomes "15.3" -> rounds to 15
    assert closest_integer("15.30") == 15
    assert closest_integer("-15.30") == -15
    assert closest_integer("15.70") == 16
    assert closest_integer("-15.70") == -16
    assert closest_integer("10.00") == 10
    assert closest_integer("-10.00") == -10


def test_half_with_extra_digits():
    # Not exactly ".5" at the end, so standard rounding applies
    assert closest_integer("15.51") == 16
    assert closest_integer("-15.51") == -16
    assert closest_integer("15.49") == 15
    assert closest_integer("-15.49") == -15


def test_empty_string():
    assert closest_integer("") == 0


def test_large_values():
    assert closest_integer("1000000.4") == 1000000
    assert closest_integer("1000000.6") == 1000001
    assert closest_integer("-1000000.5") == -1000001
    assert closest_integer("1000000.5") == 1000001
