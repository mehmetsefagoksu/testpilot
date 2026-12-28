from solution import *

def test_normal_cases():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_reverse_order():
    # Test when planet2 is closer to the Sun than planet1
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_adjacent_planets():
    # Planets right next to each other have no planets between them
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Saturn", "Uranus") == ()

def test_same_planet():
    # Same planet for both arguments should return an empty tuple
    assert bf("Earth", "Earth") == ()
    assert bf("Mars", "Mars") == ()

def test_invalid_planet_names():
    # Invalid planet names or misspellings/case-sensitivity
    assert bf("Pluto", "Earth") == ()
    assert bf("Earth", "Pluto") == ()
    assert bf("earth", "Mercury") == ()  # Case-sensitive check
    assert bf("", "Venus") == ()
    assert bf("Jupiter", "") == ()
