from solution import *


def test_docstring_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Venus", "Earth") == ()
    assert bf("Uranus", "Neptune") == ()
    assert bf("Neptune", "Uranus") == ()


def test_same_planet():
    for p in ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"):
        assert bf(p, p) == ()


def test_extremes_both_directions():
    expected = ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Mercury", "Neptune") == expected
    assert bf("Neptune", "Mercury") == expected


def test_order_is_sun_distance_regardless_of_argument_order():
    assert bf("Venus", "Mars") == ("Earth",)
    assert bf("Mars", "Venus") == ("Earth",)
    assert bf("Saturn", "Jupiter") == ()
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Neptune", "Saturn") == ("Uranus",)
    assert bf("Mars", "Mercury") == ("Venus", "Earth")


def test_other_pairs():
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Earth", "Neptune") == ("Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Jupiter", "Earth") == ("Mars",)
    assert bf("Saturn", "Venus") == ("Earth", "Mars", "Jupiter")
    assert bf("Neptune", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")


def test_return_type_is_tuple():
    assert isinstance(bf("Jupiter", "Neptune"), tuple)
    assert isinstance(bf("Mercury", "Venus"), tuple)
    assert isinstance(bf("Nowhere", "Venus"), tuple)


def test_invalid_planet_names():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("Pluto", "Pluto") == ()
    assert bf("mercury", "Venus") == ()
    assert bf("Mercury", "neptune") == ()
    assert bf("", "Venus") == ()
    assert bf("Mercury", "") == ()
    assert bf("", "") == ()
    assert bf("Sun", "Earth") == ()
    assert bf("Earth", "Moon") == ()
    assert bf("Earth ", "Mars") == ()
    assert bf(" Earth", "Mars") == ()


def test_non_string_invalid_inputs():
    assert bf(None, "Venus") == ()
    assert bf("Venus", None) == ()
    assert bf(None, None) == ()
    assert bf(3, "Venus") == ()
    assert bf("Venus", 4) == ()
