import pytest
from solution import bf

def test_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_reverse_order():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)

def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Earth", "Mars") == ()

def test_same_planet():
    assert bf("Earth", "Earth") == ()

def test_invalid_planets():
    assert bf("Pluto", "Earth") == ()
    assert bf("Earth", "NotAPlanet") == ()
    assert bf("", "") == ()
