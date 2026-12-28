from solution import *

def test_closest_integer_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15

def test_closest_integer_trailing_zeros():
    assert closest_integer("15.50") == 16
    assert closest_integer("-15.50") == -16
    assert closest_integer("10.00") == 10

def test_closest_integer_normal_rounding():
    assert closest_integer("15.7") == 16
    assert closest_integer("-15.7") == -16
    assert closest_integer("15.2") == 15
    assert closest_integer("-15.2") == -15
