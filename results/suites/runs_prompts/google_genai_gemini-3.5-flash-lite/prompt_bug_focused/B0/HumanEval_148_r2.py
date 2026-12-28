from solution import *

def test_normal_order_jupiter_neptune():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")

def test_reverse_order_earth_mercury():
    assert bf("Earth", "Mercury") == ("Venus",)

def test_wide_range_mercury_uranus():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_adjacent_planets():
    assert bf("Earth", "Mars") == ()
    assert bf("Mars", "Earth") == ()

def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()
    assert bf("Neptune", "Neptune") == ()

def test_invalid_planet_names():
    assert bf("Pluto", "Earth") == ()
    assert bf("Earth", "Pluto") == ()
    assert bf("NotAPlanet", "AlsoNotAPlanet") == ()
    assert bf("", "Earth") == ()
    assert bf("earth", "Mars") == ()  # Case-sensitivity check

def test_edge_planets_first_and_last():
    assert bf("Mercury", "Neptune") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
