import pytest
from solution import *


def test_example_jupiter_neptune():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_example_earth_mercury():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_example_mercury_uranus():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets_returns_empty():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Earth", "Mars") == ()
    assert bf("Neptune", "Uranus") == ()


def test_reverse_order_gives_same_result():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_first_and_last_planet():
    assert bf("Mercury", "Neptune") == (
        "Venus",
        "Earth",
        "Mars",
        "Jupiter",
        "Saturn",
        "Uranus",
    )
    assert bf("Neptune", "Mercury") == (
        "Venus",
        "Earth",
        "Mars",
        "Jupiter",
        "Saturn",
        "Uranus",
    )


def test_single_planet_between():
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Venus", "Mars") == ("Earth",)
    assert bf("Uranus", "Neptune") == ()


def test_same_planet_returns_empty():
    for planet in (
        "Mercury",
        "Venus",
        "Earth",
        "Mars",
        "Jupiter",
        "Saturn",
        "Uranus",
        "Neptune",
    ):
        assert bf(planet, planet) == ()


def test_invalid_planet_names_return_empty():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("pluto", "Pluto") == ()
    assert bf("", "Venus") == ()
    assert bf("Venus", "") == ()
    assert bf("", "") == ()
    assert bf("mercury", "venus") == ()
    assert bf("MERCURY", "MARS") == ()
    assert bf("Earth ", "Mercury") == ()
    assert bf(" Sun", "Neptune") == ()


def test_type_of_result_is_tuple():
    result = bf("Mercury", "Uranus")
    assert isinstance(result, tuple)
    assert isinstance(bf("Mercury", "Venus"), tuple)
    assert isinstance(bf("Invalid", "Mercury"), tuple)


def test_all_pairs_contain_only_intermediate_planets():
    planets = (
        "Mercury",
        "Venus",
        "Earth",
        "Mars",
        "Jupiter",
        "Saturn",
        "Uranus",
        "Neptune",
    )
    for i, p1 in enumerate(planets):
        for j, p2 in enumerate(planets):
            result = bf(p1, p2)
            if i == j:
                assert result == ()
            else:
                lo, hi = sorted((i, j))
                assert result == planets[lo + 1:hi]
