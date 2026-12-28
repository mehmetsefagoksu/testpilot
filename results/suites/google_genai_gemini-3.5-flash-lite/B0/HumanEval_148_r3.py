from solution import *

def test_between_planets_forward():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")

def test_between_planets_backward():
    assert bf("Earth", "Mercury") == ("Venus",)

def test_wide_range():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_adjacent_planets():
    assert bf("Earth", "Mars") == ()

def test_same_planet():
    assert bf("Earth", "Earth") == ()

def test_invalid_first_planet():
    assert bf("Pluto", "Earth") == ()

def test_invalid_second_planet():
    assert bf("Earth", "Pluto") == ()

def test_both_invalid_planets():
    assert bf("Krypton", "Tatooine") == ()

def test_case_sensitivity():
    assert bf("earth", "Mars") == ()
