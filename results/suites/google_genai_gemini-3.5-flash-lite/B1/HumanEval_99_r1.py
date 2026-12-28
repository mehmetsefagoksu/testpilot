from solution import closest_integer

def test_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15

def test_trailing_zeros():
    assert closest_integer("14.500") == 15
    assert closest_integer("-14.500") == -15
    assert closest_integer("10.00") == 10

def test_rounding_directions():
    assert closest_integer("14.4") == 14
    assert closest_integer("14.6") == 15
    assert closest_integer("-14.4") == -14
    assert closest_integer("-14.6") == -15
