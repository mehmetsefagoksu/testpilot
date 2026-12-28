import pytest
from solution import closest_integer


def test_closest_integer_whole_numbers():
    assert closest_integer("10") == 10
    assert closest_integer("0") == 0
    assert closest_integer("-5") == -5


def test_closest_integer_standard_rounding():
    assert closest_integer("15.3") == 15
    assert closest_integer("15.7") == 16
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16


def test_closest_integer_equidistant_away_from_zero():
    # .5 rounding away from zero
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1


def test_closest_integer_trailing_zeros():
    assert closest_integer("15.50") == 16
    assert closest_integer("-15.50") == -16
    assert closest_integer("10.0") == 10
