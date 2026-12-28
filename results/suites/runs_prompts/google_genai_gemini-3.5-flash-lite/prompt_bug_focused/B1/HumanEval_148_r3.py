from solution import bf

def test_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_reverse_order():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)

def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()

def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Saturn", "Uranus") == ()

def test_invalid_planets():
    assert bf("Pluto", "Earth") == ()
    assert bf("Earth", "Pluto") == ()
    assert bf("NotAPlanet", "AlsoNotAPlanet") == ()
    assert bf("", "") == ()
    assert bf("earth", "mars") == ()  # Case sensitivity check
