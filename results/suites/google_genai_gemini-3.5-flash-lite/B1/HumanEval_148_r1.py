from solution import bf

def test_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Earth") == ()
    assert bf("Mars", "Jupiter") == ()
    assert bf("Neptune", "Uranus") == ()

def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()
    assert bf("Neptune", "Neptune") == ()

def test_invalid_planets():
    assert bf("Pluto", "Earth") == ()
    assert bf("Earth", "Pluto") == ()
    assert bf("NotAPlanet", "AlsoNotAPlanet") == ()
    assert bf("", "") == ()
    assert bf("earth", "mercury") == ()  # Case sensitivity check

def test_reverse_order():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
    assert bf("Mercury", "Earth") == ("Venus",)

def test_all_planets_extremes():
    assert bf("Mercury", "Neptune") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
