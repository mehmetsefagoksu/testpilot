from solution import *


def test_integer_strings():
    assert closest_integer("10") == 10
    assert closest_integer("0") == 0
    assert closest_integer("100") == 100
    assert closest_integer("-7") == -7
    assert closest_integer("-1") == -1


def test_simple_decimals():
    assert closest_integer("15.3") == 15
    assert closest_integer("15.7") == 16
    assert closest_integer("15.000000000000002") == 15
    assert closest_integer("14.4") == 14
    assert closest_integer("0.4") == 0
    assert closest_integer("0.6") == 1


def test_negative_decimals():
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16
    assert closest_integer("-0.4") == 0
    assert closest_integer("-0.6") == -1


def test_half_rounds_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1
    assert closest_integer("1.5") == 2
    assert closest_integer("-1.5") == -2
    assert closest_integer("2.5") == 3
    assert closest_integer("-2.5") == -3


def test_trailing_zeros_stripped_for_half_detection():
    assert closest_integer("14.50") == 15
    assert closest_integer("-14.50") == -15
    assert closest_integer("2.500") == 3
    assert closest_integer("-2.500") == -3
    assert closest_integer("15.000000") == 15
    assert closest_integer("-15.000000") == -15


def test_half_with_extra_decimals_not_treated_as_half():
    assert closest_integer("14.51") == 15
    assert closest_integer("14.59") == 15
    assert closest_integer("-14.51") == -15
    assert closest_integer("-14.59") == -15


def test_just_below_half():
    assert closest_integer("14.49") == 14
    assert closest_integer("14.4999") == 14
    assert closest_integer("-14.49") == -14
    assert closest_integer("-14.4999") == -14


def test_large_values():
    assert closest_integer("1000000") == 1000000
    assert closest_integer("1000000.5") == 1000001
    assert closest_integer("-1000000.5") == -1000001
    assert closest_integer("123456789") == 123456789


def test_returns_int_type():
    assert isinstance(closest_integer("10"), int)
    assert isinstance(closest_integer("15.3"), int)
    assert isinstance(closest_integer("14.5"), int)
    assert isinstance(closest_integer("-14.5"), int)


def test_leading_plus_sign():
    assert closest_integer("+3") == 3
    assert closest_integer("+3.4") == 3
    assert closest_integer("+3.5") == 4
