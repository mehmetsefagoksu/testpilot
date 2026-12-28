from solution import closest_integer


def test_closest_integer_basic_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15


def test_closest_integer_equidistant_away_from_zero():
    # Positive .5 cases -> ceil
    assert closest_integer("14.5") == 15
    assert closest_integer("0.5") == 1
    # Negative .5 cases -> floor
    assert closest_integer("-14.5") == -15
    assert closest_integer("-0.5") == -1


def test_closest_integer_with_trailing_zeros():
    # Trailing zeros after decimal point
    assert closest_integer("14.50") == 15
    assert closest_integer("14.500") == 15
    assert closest_integer("15.300") == 15
    assert closest_integer("-14.50") == -15


def test_closest_integer_standard_rounding():
    assert closest_integer("14.4") == 14
    assert closest_integer("14.6") == 15
    assert closest_integer("-14.4") == -14
    assert closest_integer("-14.6") == -15


def test_closest_integer_integers_as_strings():
    assert closest_integer("0") == 0
    assert closest_integer("100") == 100
    assert closest_integer("-100") == -100


def test_closest_integer_empty_string():
    assert closest_integer("") == 0


def test_closest_integer_boundary_values_near_half():
    # Just below and just above .5 for positive
    assert closest_integer("14.49") == 14
    assert closest_integer("14.51") == 15

    # Just below and just above .5 for negative (note: -14.51 is closer to -15, -14.49 to -14)
    assert closest_integer("-14.49") == -14
    assert closest_integer("-14.51") == -15
