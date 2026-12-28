import pytest
from solution import bf


def test_docstring_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Earth") == ()
    assert bf("Mars", "Jupiter") == ()
    assert bf("Uranus", "Neptune") == ()


def test_reversed_adjacent_planets():
    assert bf("Venus", "Mercury") == ()
    assert bf("Earth", "Venus") == ()
    assert bf("Jupiter", "Mars") == ()
    assert bf("Neptune", "Uranus") == ()


def test_outermost_pair_both_directions():
    assert bf("Mercury", "Neptune") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )
    assert bf("Neptune", "Mercury") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )


def test_same_planet():
    for planet in ("Mercury", "Venus", "Earth", "Mars",
                   "Jupiter", "Saturn", "Uranus", "Neptune"):
        assert bf(planet, planet) == ()


def test_invalid_planet_names():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("Pluto", "Earth") == ()
    assert bf("earth", "Mars") == ()
    assert bf("MERCURY", "Venus") == ()
    assert bf("", "Venus") == ()
    assert bf("Venus", "") == ()
    assert bf("", "") == ()
    assert bf("Sun", "Moon") == ()


def test_empty_result_when_invalid_even_if_other_valid():
    assert bf("Not a planet", "Mercury") == ()
    assert bf("Neptune", "Not a planet") == ()


def test_specific_pairs_forward():
    assert bf("Mercury", "Mars") == ("Venus", "Earth")
    assert bf("Earth", "Jupiter") == ("Mars",)
    assert bf("Jupiter", "Uranus") == ("Saturn",)
    assert bf("Saturn", "Neptune") == ("Uranus",)


def test_specific_pairs_backward():
    assert bf("Mars", "Mercury") == ("Venus", "Earth")
    assert bf("Jupiter", "Earth") == ("Mars",)
    assert bf("Uranus", "Jupiter") == ("Saturn",)
    assert bf("Neptune", "Saturn") == ("Uranus",)


def test_result_is_tuple():
    result = bf("Mercury", "Uranus")
    assert isinstance(result, tuple)


def test_order_is_by_proximity_to_sun():
    assert bf("Venus", "Saturn") == ("Earth", "Mars", "Jupiter")
    assert bf("Saturn", "Venus") == ("Earth", "Mars", "Jupiter")
