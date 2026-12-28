from solution import *

PLANETS = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")


def test_docstring_example_jupiter_neptune():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_docstring_example_earth_mercury():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_docstring_example_mercury_uranus():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets_forward():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Earth") == ()
    assert bf("Earth", "Mars") == ()
    assert bf("Mars", "Jupiter") == ()
    assert bf("Jupiter", "Saturn") == ()
    assert bf("Saturn", "Uranus") == ()
    assert bf("Uranus", "Neptune") == ()


def test_adjacent_planets_backward():
    assert bf("Venus", "Mercury") == ()
    assert bf("Earth", "Venus") == ()
    assert bf("Mars", "Earth") == ()
    assert bf("Jupiter", "Mars") == ()
    assert bf("Saturn", "Jupiter") == ()
    assert bf("Uranus", "Saturn") == ()
    assert bf("Neptune", "Uranus") == ()


def test_same_planet_returns_empty_tuple():
    for planet in PLANETS:
        assert bf(planet, planet) == ()


def test_full_range_mercury_to_neptune():
    assert bf("Mercury", "Neptune") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )


def test_full_range_neptune_to_mercury():
    assert bf("Neptune", "Mercury") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )


def test_order_is_already_sorted_by_proximity_to_sun():
    assert bf("Mars", "Neptune") == ("Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mars") == ("Jupiter", "Saturn", "Uranus")


def test_single_planet_between():
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Saturn", "Neptune") == ("Uranus",)
    assert bf("Neptune", "Saturn") == ("Uranus",)


def test_middle_ranges():
    assert bf("Venus", "Jupiter") == ("Earth", "Mars")
    assert bf("Jupiter", "Venus") == ("Earth", "Mars")
    assert bf("Earth", "Saturn") == ("Mars", "Jupiter")
    assert bf("Saturn", "Earth") == ("Mars", "Jupiter")
    assert bf("Mars", "Uranus") == ("Jupiter", "Saturn")
    assert bf("Uranus", "Mars") == ("Jupiter", "Saturn")


def test_tuple_type_returned():
    assert isinstance(bf("Mercury", "Neptune"), tuple)
    assert isinstance(bf("Mercury", "Venus"), tuple)
    assert isinstance(bf("Mercury", "Mercury"), tuple)


def test_invalid_planet_names():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("Pluto", "Pluto") == ()
    assert bf("Pluto", "Vulcan") == ()


def test_case_sensitive_names():
    assert bf("mercury", "neptune") == ()
    assert bf("MERCURY", "NEPTUNE") == ()
    assert bf("Mercury", "neptune") == ()
    assert bf("mercury", "Neptune") == ()


def test_empty_and_whitespace_strings():
    assert bf("", "") == ()
    assert bf("", "Mercury") == ()
    assert bf("Mercury", "") == ()
    assert bf(" Mercury", "Neptune") == ()
    assert bf("Mercury", "Neptune ") == ()


def test_other_invalid_strings():
    assert bf("Sun", "Earth") == ()
    assert bf("Moon", "Earth") == ()
    assert bf("Earth", "earth") == ()
    assert bf("Mars", "MARS") == ()


def test_symmetry_for_all_pairs():
    for p1 in PLANETS:
        for p2 in PLANETS:
            assert bf(p1, p2) == bf(p2, p1)


def test_first_present_on_invalid_second():
    assert bf("Saturn", "X") == ()
    assert bf("X", "Saturn") == ()
