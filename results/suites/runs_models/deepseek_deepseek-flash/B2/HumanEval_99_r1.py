from solution import *


def test_integer_string():
    assert closest_integer("10") == 10
    assert closest_integer("-10") == -10
    assert closest_integer("0") == 0
    assert closest_integer("15.3") == 15


def test_half_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1


def test_trailing_zeros():
    assert closest_integer("10.000") == 10
    assert closest_integer("14.500") == 15
    assert closest_integer("-14.500") == -15
    assert closest_integer("15.30") == 15
    assert closest_integer("14.5000") == 15


def test_half_positive_negative():
    assert closest_integer("2.5") == 3
    assert closest_integer("-2.5") == -3
    assert closest_integer("100.5") == 101
    assert closest_integer("-100.5") == -101


def test_round_plain():
    assert closest_integer("1.3") == 1
    assert closest_integer("-1.3") == -1
    assert closest_integer("1.7") == 2
    assert closest_integer("-1.7") == -2
    assert closest_integer("3.25") == 3
    assert closest_integer("-3.25") == -3


def test_zero_and_sign_variants():
    assert closest_integer("-0") == 0
    assert closest_integer("+7") == 7
    assert closest_integer("1e1") == 10
