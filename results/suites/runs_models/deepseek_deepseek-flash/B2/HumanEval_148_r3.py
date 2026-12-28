from solution import *


def test_jupiter_to_neptune():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_earth_to_mercury():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_mercury_to_uranus():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Neptune", "Uranus") == ()
    assert bf("Uranus", "Neptune") == ()


def test_reversed_order():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
    assert bf("Saturn", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter")


def test_same_planet():
    assert bf("Mercury", "Mercury") == ()
    assert bf("Neptune", "Neptune") == ()
    assert bf("Saturn", "Saturn") == ()


def test_invalid_names():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("", "") == ()
    assert bf("mercury", "Venus") == ()
    assert bf("VENUS", "Earth") == ()


def test_boundaries():
    assert bf("Mercury", "Neptune") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")


def test_result_is_tuple():
    result = bf("Mars", "Jupiter")
    assert isinstance(result, tuple)
    assert result == ()
