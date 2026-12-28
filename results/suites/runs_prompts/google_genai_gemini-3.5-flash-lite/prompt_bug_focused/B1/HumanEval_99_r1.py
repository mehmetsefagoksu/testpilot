from solution import closest_integer

def test_basic():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15

def test_equidistant_positive():
    assert closest_integer("14.5") == 15
    assert closest_integer("14.50") == 15

def test_equidistant_negative():
    assert closest_integer("-14.5") == -15
    assert closest_integer("-14.50") == -15

def test_rounding_standard():
    assert closest_integer("15.6") == 16
    assert closest_integer("15.4") == 15
    assert closest_integer("-15.6") == -16
    assert closest_integer("-15.4") == -15

def test_trailing_zeros():
    assert closest_integer("15.300") == 15
    assert closest_integer("14.500") == 15
    assert closest_integer("-14.500") == -15
