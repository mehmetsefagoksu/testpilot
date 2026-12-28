import pytest
from solution import *


def test_integers():
    assert closest_integer("10") == 10
    assert closest_integer("0") == 0
    assert closest_integer("-7") == -7
    assert closest_integer("123456") == 123456


def test_positive_decimals():
    assert closest_integer("15.3") == 15
    assert closest_integer("15.7") == 16
    assert closest_integer("0.4") == 0
    assert closest_integer("0.6") == 1


def test_negative_decimals():
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16
    assert closest_integer("-0.4") == 0
    assert closest_integer("-0.6") == -1


def test_ties_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1
    assert closest_integer("2.5") == 3
    assert closest_integer("-2.5") == -3


def test_trailing_zeros():
    assert closest_integer("14.50") == 15
    assert closest_integer("-14.50") == -15
    assert closest_integer("15.30") == 15
    assert closest_integer("15.3000") == 15
    assert closest_integer("10.0") == 10
    assert closest_integer("-10.00") == -10


def test_no_dot_trailing_zero():
    assert closest_integer("20") == 20
    assert closest_integer("-30") == -30


def test_scientific_notation():
    assert closest_integer("1e1") == 10
    assert closest_integer("-1e1") == -10


def test_tie_with_negative_zero_value():
    # "-0.50" is trimmed to "-0.5", which is not > 0, so floor gives -1
    assert closest_integer("-0.50") == -1


def test_empty_string_raises():
    # an empty string cannot be converted to a float, so ValueError propagates
    with pytest.raises(ValueError):
        closest_integer("")
