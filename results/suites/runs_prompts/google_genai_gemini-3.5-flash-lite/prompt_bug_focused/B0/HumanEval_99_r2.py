from solution import closest_integer


def test_closest_integer_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15


def test_closest_integer_basic_rounding():
    assert closest_integer("10.4") == 10
    assert closest_integer("10.6") == 11
    assert closest_integer("-10.4") == -10
    assert closest_integer("-10.6") == -11


def test_closest_integer_equidistant_boundaries():
    # Positive equidistant (.5) rounds away from zero (ceil)
    assert closest_integer("0.5") == 1
    assert closest_integer("1.5") == 2
    assert closest_integer("2.5") == 3

    # Negative equidistant (.5) rounds away from zero (floor)
    assert closest_integer("-0.5") == -1
    assert closest_integer("-1.5") == -2
    assert closest_integer("-2.5") == -3


def test_closest_integer_trailing_zeros():
    # .count('.') == 1 and trailing '0' removal branch
    assert closest_integer("15.0") == 15
    assert closest_integer("15.300") == 15
    assert closest_integer("14.50") == 15
    assert closest_integer("-14.500") == -15


def test_closest_integer_empty_string():
    assert closest_integer("") == 0


def test_closest_integer_round_half_to_even_behavior_override():
    # Standard round() in python might use round-to-even, 
    # but let's test values that test standard round or .5 detection.
    # Note: "2.5" ends in .5 so it hits the specific .5 branch.
    # What about "2.51"? It does not end in .5.
    assert closest_integer("2.51") == 3
    assert closest_integer("2.49") == 2
