from solution import bf


def test_normal_order():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_reverse_order():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_wide_range():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets():
    assert bf("Earth", "Mars") == ()
    assert bf("Venus", "Earth") == ()


def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()


def test_invalid_planet_first():
    assert bf("Pluto", "Earth") == ()


def test_invalid_planet_second():
    assert bf("Earth", "Pluto") == ()


def test_invalid_planets_both():
    assert bf("Pluto", "Ceres") == ()


def test_case_sensitivity():
    assert bf("earth", "jupiter") == ()
    assert bf("EARTH", "Jupiter") == ()
