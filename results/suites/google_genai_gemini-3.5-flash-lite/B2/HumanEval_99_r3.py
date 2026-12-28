from solution import *

def test_basic():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15

def test_trailing_zeros():
    assert closest_integer("15.300") == 15

def test_negative_point_five_and_others():
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.300") == -15
