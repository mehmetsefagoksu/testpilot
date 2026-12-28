import pytest
from solution import *


def test_jupiter_neptune():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_neptune_jupiter_order_independent():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")


def test_earth_mercury():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_mercury_earth():
    assert bf("Mercury", "Earth") == ("Venus",)


def test_mercury_uranus():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_uranus_mercury():
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Uranus", "Neptune") == ()
    assert bf("Neptune", "Uranus") == ()


def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()
    assert bf("Neptune", "Neptune") == ()


def test_invalid_names():
    assert bf("Pluto", "Mars") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("Pluto", "Pluto") == ()
    assert bf("mercury", "earth") == ()
    assert bf("", "Mars") == ()
    assert bf("Earth", "") == ()
    assert bf("", "") == ()


def test_full_range():
    assert bf("Mercury", "Neptune") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )
    assert bf("Neptune", "Mercury") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )


def test_single_planet_between():
    assert bf("Mars", "Jupiter") == ()
    assert bf("Earth", "Mars") == ()
    assert bf("Mars", "Earth") == ()
    assert bf("Venus", "Mars") == ("Earth",)


def test_returns_tuple_type():
    result = bf("Jupiter", "Neptune")
    assert isinstance(result, tuple)
    assert isinstance(bf("Earth", "Mercury"), tuple)
    assert isinstance(bf("Pluto", "Earth"), tuple)
