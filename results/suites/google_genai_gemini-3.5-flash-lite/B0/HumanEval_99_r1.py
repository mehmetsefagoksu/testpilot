from solution import closest_integer

def test_closest_integer_basic():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15

def test_closest_integer_equidistant_positive():
    assert closest_integer("14.5") == 15
    assert closest_integer("0.5") == 1
    assert closest_integer("2.5") == 3

def test_closest_integer_equidistant_negative():
    assert closest_integer("-14.5") == -15
    assert closest_integer("-0.5") == -1
    assert closest_integer("-2.5") == -3

def test_closest_integer_rounding_standard():
    assert closest_integer("14.4") == 14
    assert closest_integer("14.6") == 15
    assert closest_integer("-14.4") == -14
    assert closest_integer("-14.6") == -15

def test_closest_integer_trailing_zeros():
    assert closest_integer("15.500") == 16
    assert closest_integer("15.300") == 15
    assert closest_integer("-15.500") == -16

def test_closest_integer_empty_string():
    assert closest_integer("") == 0
