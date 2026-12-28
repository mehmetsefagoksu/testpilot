import pytest
from solution import bf

def test_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_reverse_order():
    # Test when planet2 comes before planet1
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_adjacent_planets():
    # No planets between adjacent planets
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Saturn", "Uranus") == ()
    assert bf("Neptune", "Uranus") == ()

def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()
    assert bf("Neptune", "Neptune") == ()

def test_invalid_planets():
    assert bf("Pluto", "Earth") == ()
    assert bf("Earth", "Pluto") == ()
    assert bf("Pluto", "Mars") == ()
    assert bf("", "Earth") == ()
    assert bf("Earth", "") == ()
    assert bf("earth", "Mars") == ()  # Case sensitivity check
    assert bf("EARTH", "Mars") == ()

def test_all_planets():
    # Full range from first to last
    assert bf("Mercury", "Neptune") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
