from solution import closest_integer

def test_closest_integer_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15

def test_closest_integer_various():
    assert closest_integer("0") == 0
    assert closest_integer("0.0") == 0
    assert closest_integer("14.2") == 14
    assert closest_integer("14.8") == 15
    assert closest_integer("-14.2") == -14
    assert closest_integer("-14.8") == -15
    assert closest_integer("15.500") == 16
    assert closest_integer("-15.500") == -16
