from solution import closest_integer

def test_closest_integer_basic_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15

def test_closest_integer_standard_rounding():
    assert closest_integer("14.2") == 14
    assert closest_integer("14.7") == 15
    assert closest_integer("-14.2") == -14
    assert closest_integer("-14.7") == -15

def test_closest_integer_equidistant_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1

def test_closest_integer_trailing_zeros():
    assert closest_integer("15.500") == 16
    assert closest_integer("-15.500") == -16
    assert closest_integer("10.00") == 10

def test_closest_integer_empty_string():
    assert closest_integer("") == 0
