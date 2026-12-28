from solution import bf

def test_example_cases():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_reverse_order():
    # Test when planet2 comes before planet1 in the solar system
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)

def test_adjacent_planets():
    # Planets right next to each other have no planets between them
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Saturn", "Uranus") == ()
    assert bf("Neptune", "Uranus") == ()

def test_same_planet():
    # Same planet names should return an empty tuple
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()

def test_invalid_planets():
    # Invalid planet names (typos, case sensitivity, completely fake names)
    assert bf("Earth", "Pluto") == ()
    assert bf("Pluto", "Earth") == ()
    assert bf("earth", "Mars") == ()
    assert bf("JUPITER", "Neptune") == ()
    assert bf("", "") == ()
    assert bf("NotAPlanet", "AlsoNotAPlanet") == ()

def test_boundaries():
    # Checking outermost planets
    assert bf("Mercury", "Neptune") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
