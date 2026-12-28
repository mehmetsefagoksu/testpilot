from solution import *

def test_closest_integer_basic_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15

def test_closest_integer_equidistant_positive():
    # .5 rounding away from zero (up for positive)
    assert closest_integer("14.5") == 15
    assert closest_integer("0.5") == 1
    assert closest_integer("1.5") == 2

def test_closest_integer_equidistant_negative():
    # .5 rounding away from zero (down for negative)
    assert closest_integer("-14.5") == -15
    assert closest_integer("-0.5") == -1
    assert closest_integer("-1.5") == -2

def test_closest_integer_trailing_zeros():
    # Triggers the trailing zero removal branch
    assert closest_integer("14.50") == 15
    assert closest_integer("15.00") == 15
    assert closest_integer("-14.500") == -15
    assert closest_integer("10.0") == 10

def test_closest_integer_standard_rounding():
    # Standard round() behavior
    assert closest_integer("14.4") == 14
    assert closest_integer("14.6") == 15
    assert closest_integer("-14.4") == -14
    assert closest_integer("-14.6") == -15

def test_closest_integer_empty_string():
    assert closest_integer("") == 0

def test_closest_integer_boundary_dot_five_parsing():
    # Checks value[-2:] == '.5' logic specifically
    assert closest_integer("2.5") == 3
    assert closest_integer("-2.5") == -3
    # A string ending in .5 but with length or format variations
    assert closest_integer("100.5") == 101
    assert closest_integer("-100.5") == -101
