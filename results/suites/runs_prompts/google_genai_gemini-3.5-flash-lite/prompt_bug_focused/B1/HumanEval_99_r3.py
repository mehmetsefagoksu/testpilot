from solution import closest_integer

def test_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15

def test_trailing_zeros():
    assert closest_integer("15.500") == 16
    assert closest_integer("-15.500") == -16
    assert closest_integer("10.00") == 10

def test_rounding_away_from_zero():
    assert closest_integer("1.5") == 2
    assert closest_integer("-1.5") == -2
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1

def test_normal_rounding():
    assert closest_integer("1.4") == 1
    assert closest_integer("1.6") == 2
    assert closest_integer("-1.4") == -1
    assert closest_integer("-1.6") == -2
