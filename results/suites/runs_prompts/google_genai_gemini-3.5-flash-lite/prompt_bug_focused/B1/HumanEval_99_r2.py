from solution import closest_integer

def test_closest_integer_basic():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15

def test_closest_integer_equidistant():
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1

def test_closest_integer_trailing_zeros():
    assert closest_integer("15.50") == 16
    assert closest_integer("14.500") == 15
    assert closest_integer("15.00") == 15
    assert closest_integer("-14.500") == -15

def test_closest_integer_other_decimals():
    assert closest_integer("15.6") == 16
    assert closest_integer("-15.6") == -16
    assert closest_integer("15.4") == 15
    assert closest_integer("-15.4") == -15
