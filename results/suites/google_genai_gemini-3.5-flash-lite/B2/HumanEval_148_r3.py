from solution import *

def test_bf_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_bf_invalid_planets():
    assert bf("Pluto", "Mars") == ()
    assert bf("Mars", "Pluto") == ()
    assert bf("NotAPlanet", "AlsoNotAPlanet") == ()

def test_bf_same_planet():
    assert bf("Earth", "Earth") == ()

def test_bf_reverse_order():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")

def test_bf_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
