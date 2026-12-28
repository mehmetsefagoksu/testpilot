import pytest
from solution import bf


def test_planets_between_jupiter_and_neptune():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_planets_between_neptune_and_jupiter():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")


def test_planets_between_earth_and_mercury():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_planets_between_mercury_and_earth():
    assert bf("Mercury", "Earth") == ("Venus",)


def test_planets_between_mercury_and_uranus():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets():
    assert bf("Earth", "Mars") == ()


def test_same_planet():
    assert bf("Earth", "Earth") == ()


def test_invalid_first_planet():
    assert bf("Pluto", "Earth") == ()


def test_invalid_second_planet():
    assert bf("Earth", "Krypton") == ()


def test_both_invalid_planets():
    assert bf("Alpha", "Beta") == ()
